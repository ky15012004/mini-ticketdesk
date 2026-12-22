from __future__ import annotations

import logging
from datetime import timedelta
from pathlib import Path
from typing import Any

from django.core.cache import cache
from django.core.files.uploadedfile import UploadedFile
from django.db import transaction
from django.db.models import Count, F, Q
from django.utils import timezone

from apps.accounts.models import Role, User

from .models import Attachment, Status, Ticket, TicketHistory
from .tasks import notify_ticket_updated

logger = logging.getLogger(__name__)

DASHBOARD_STATS_CACHE_KEY = "dashboard:stats:v1"
DASHBOARD_CACHE_TTL = 300
MAX_ATTACHMENT_SIZE = 5 * 1024 * 1024  # 5 MB
ALLOWED_ATTACHMENT_EXTENSIONS = {"png", "jpg", "jpeg", "pdf", "docx"}


class TicketError(Exception):
    """Ngoại lệ nghiệp vụ gốc của module tickets."""


class TicketClosedError(TicketError):
    """Ném ra khi thao tác thay đổi trên một ticket đã đóng (409 Conflict)."""


class InvalidAssigneeError(TicketError):
    """Ném ra khi gán ticket cho tài khoản không phải nhân viên hỗ trợ/quản lý."""


class AttachmentValidationError(TicketError):
    """Ném ra khi tệp đính kèm sai định dạng hoặc vượt quá 5 MB."""


def invalidate_dashboard_stats() -> None:
    """Xóa cache thống kê Dashboard khi dữ liệu Ticket thay đổi."""
    try:
        cache.delete(DASHBOARD_STATS_CACHE_KEY)
    except Exception as exc:  # pragma: no cover
        logger.warning("Không thể xóa Redis cache Dashboard: %s", exc)


def schedule_ticket_notification(ticket_id: int, event_type: str) -> None:
    """Đẩy task gửi email thông báo an toàn sau khi DB transaction đã commit."""
    try:
        notify_ticket_updated.delay(ticket_id, event_type)
    except Exception as exc:  # pragma: no cover
        logger.warning("Broker Celery tạm thời chưa phản hồi cho Ticket #%s: %s", ticket_id, exc)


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

    pk = ticket.pk
    transaction.on_commit(lambda: invalidate_dashboard_stats())
    transaction.on_commit(lambda: schedule_ticket_notification(pk, "assigned"))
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

    pk = ticket.pk
    transaction.on_commit(lambda: invalidate_dashboard_stats())
    transaction.on_commit(lambda: schedule_ticket_notification(pk, f"status:{new_status_name}"))
    return ticket


def validate_uploaded_attachment(uploaded_file: UploadedFile) -> tuple[str, str, int]:
    """Kiểm tra phần mở rộng whitelist và dung lượng <= 5 MB của tệp đính kèm."""
    original_name = Path(uploaded_file.name or "").name
    ext = original_name.rsplit(".", 1)[-1].lower() if "." in original_name else ""
    if ext not in ALLOWED_ATTACHMENT_EXTENSIONS:
        allowed_str = ", ".join(sorted(ALLOWED_ATTACHMENT_EXTENSIONS))
        raise AttachmentValidationError(
            f"Định dạng tệp không hợp lệ. Chỉ chấp nhận: {allowed_str}."
        )

    size = int(uploaded_file.size or 0)
    if size <= 0:
        raise AttachmentValidationError("Tệp tải lên đang trống.")
    if size > MAX_ATTACHMENT_SIZE:
        raise AttachmentValidationError("File tối đa 5 MB.")

    content_type = getattr(uploaded_file, "content_type", "") or f"application/{ext}"
    return original_name, content_type[:50], size


@transaction.atomic
def create_ticket_attachment(
    *, ticket: Ticket, uploaded_file: UploadedFile, actor: User
) -> Attachment:
    """Kiểm định và lưu tệp đính kèm cho Ticket."""
    if ticket.status.name == Status.CLOSED:
        raise TicketClosedError("Ticket đã đóng, không thể đính kèm thêm tệp.")

    file_name, file_type, file_size = validate_uploaded_attachment(uploaded_file)
    attachment = Attachment.objects.create(
        ticket=ticket,
        uploaded_by=actor,
        file_name=file_name,
        file_path=uploaded_file,
        file_type=file_type,
        file_size=file_size,
    )
    return attachment


def compute_dashboard_stats() -> dict[str, Any]:
    """Tính toán trực tiếp chỉ số Dashboard từ PostgreSQL bằng aggregate/annotate/Q/F."""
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


def get_dashboard_stats(*, use_cache: bool = True) -> dict[str, Any]:
    """Lấy chỉ số Dashboard có lưu đệm Redis Cache (TTL 5 phút)."""
    if not use_cache:
        return compute_dashboard_stats()
    try:
        return cache.get_or_set(
            DASHBOARD_STATS_CACHE_KEY,
            compute_dashboard_stats,
            timeout=DASHBOARD_CACHE_TTL,
        )
    except Exception as exc:  # pragma: no cover
        logger.warning("Redis cache chưa sẵn sàng, fallback truy vấn trực tiếp DB: %s", exc)
        return compute_dashboard_stats()
