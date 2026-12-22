from __future__ import annotations

from datetime import timedelta
from typing import Any

from django.db import transaction
from django.db.models import Count, F, Q
from django.utils import timezone

from apps.accounts.models import Role, User

from .models import Status, Ticket, TicketHistory


class TicketError(Exception):
    """Ngoại lệ nghiệp vụ gốc của module tickets."""


class TicketClosedError(TicketError):
    """Ném ra khi thao tác thay đổi trên một ticket đã đóng (409 Conflict)."""


class InvalidAssigneeError(TicketError):
    """Ném ra khi gán ticket cho tài khoản không phải nhân viên hỗ trợ/quản lý."""


@transaction.atomic
def assign_ticket(*, ticket_id: int, agent: User, actor: User | None = None) -> Ticket:
    """Phân công nhân viên xử lý ticket an toàn với khóa dòng select_for_update."""
    if agent.is_customer and not agent.is_superuser:
        raise InvalidAssigneeError("Chỉ có thể gán ticket cho nhân viên hỗ trợ hoặc quản lý.")

    ticket = (
        Ticket.objects.select_for_update().select_related("status", "assignee").get(pk=ticket_id)
    )
    if ticket.status.name == Status.CLOSED:
        raise TicketClosedError("Ticket đã đóng, không thể phân công người xử lý.")

    old_assignee = ticket.assignee.username if ticket.assignee else ""
    update_fields = ["assignee", "updated_at"]
    ticket.assignee = agent

    if ticket.status.name == Status.NEW:
        in_progress_status, _ = Status.objects.get_or_create(
            name=Status.IN_PROGRESS,
            defaults={"description": "Đang xử lý"},
        )
        old_status = ticket.status.name
        ticket.status = in_progress_status
        update_fields.append("status")
        TicketHistory.objects.create(
            ticket=ticket,
            changed_by=actor,
            action="status_changed",
            field_name="status",
            old_value=old_status,
            new_value=in_progress_status.name,
        )

    ticket.save(update_fields=update_fields)
    TicketHistory.objects.create(
        ticket=ticket,
        changed_by=actor,
        action="assigned",
        field_name="assignee",
        old_value=old_assignee,
        new_value=agent.username,
    )
    return ticket


@transaction.atomic
def change_ticket_status(*, ticket_id: int, new_status_name: str, actor: User) -> Ticket:
    """Chuyển trạng thái vòng đời ticket an toàn, tự động cập nhật mốc thời gian."""
    ticket = Ticket.objects.select_for_update().select_related("status").get(pk=ticket_id)
    if ticket.status.name == Status.CLOSED:
        raise TicketClosedError("Ticket đã đóng, không thể thay đổi trạng thái.")

    new_status = Status.objects.get(name=new_status_name)
    if ticket.status_id == new_status.pk:
        return ticket

    old_status = ticket.status.name
    now = timezone.now()
    ticket.status = new_status
    update_fields = ["status", "updated_at"]

    if new_status_name == Status.RESOLVED:
        ticket.resolved_at = now
        update_fields.append("resolved_at")
    elif new_status_name == Status.CLOSED:
        ticket.closed_at = now
        update_fields.append("closed_at")

    ticket.save(update_fields=update_fields)
    TicketHistory.objects.create(
        ticket=ticket,
        changed_by=actor,
        action="status_changed",
        field_name="status",
        old_value=old_status,
        new_value=new_status.name,
    )
    return ticket


def get_dashboard_stats() -> dict[str, Any]:
    """Tính toán toàn bộ chỉ số Dashboard bằng ORM aggregate/annotate/Q/F."""
    now = timezone.now()
    high_sla_cutoff = now - timedelta(hours=24)
    standard_sla_cutoff = now - timedelta(days=3)

    overdue_q = Q(status__name=Status.NEW) & (
        Q(priority__level__gte=3, created_at__lt=high_sla_cutoff)
        | Q(created_at__lt=standard_sla_cutoff)
    )

    summary = Ticket.objects.aggregate(
        total=Count("id"),
        new_count=Count("id", filter=Q(status__name=Status.NEW)),
        in_progress_count=Count("id", filter=Q(status__name=Status.IN_PROGRESS)),
        resolved_count=Count("id", filter=Q(status__name=Status.RESOLVED)),
        closed_count=Count("id", filter=Q(status__name=Status.CLOSED)),
        unassigned_count=Count(
            "id",
            filter=Q(assignee__isnull=True) & ~Q(status__name=Status.CLOSED),
        ),
        overdue_count=Count("id", filter=overdue_q),
        resolved_over_24h=Count(
            "id",
            filter=Q(
                resolved_at__isnull=False,
                resolved_at__gt=F("created_at") + timedelta(hours=24),
            ),
        ),
    )

    by_status = list(
        Ticket.objects.values("status__name").annotate(total=Count("id")).order_by("status__name")
    )
    by_category = list(
        Ticket.objects.values("category__name").annotate(total=Count("id")).order_by("-total")
    )
    by_priority = list(
        Ticket.objects.values("priority__name", "priority__level")
        .annotate(total=Count("id"))
        .order_by("-priority__level")
    )
    by_agent = list(
        User.objects.filter(role__name__in=[Role.AGENT, Role.MANAGER])
        .annotate(
            open_count=Count(
                "assigned_tickets",
                filter=~Q(assigned_tickets__status__name=Status.CLOSED),
            ),
            resolved_count=Count(
                "assigned_tickets",
                filter=Q(assigned_tickets__status__name=Status.RESOLVED),
            ),
        )
        .values("id", "username", "full_name", "open_count", "resolved_count")
        .order_by("-open_count", "username")
    )

    return {
        "summary": summary,
        "by_status": by_status,
        "by_category": by_category,
        "by_priority": by_priority,
        "by_agent": by_agent,
    }
