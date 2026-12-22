from __future__ import annotations

import logging
from datetime import timedelta
from pathlib import Path

from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from django.db.models import Q
from django.utils import timezone
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

from apps.accounts.models import Role, User

from .models import Status, Ticket

logger = logging.getLogger(__name__)


@shared_task(autoretry_for=(OSError,), retry_backoff=True, max_retries=5)
def notify_ticket_updated(ticket_id: int, event_type: str = "updated") -> bool:
    """Gửi email thông báo bất đồng bộ khi ticket được phân công hoặc đổi trạng thái."""
    ticket = (
        Ticket.objects.select_related("created_by", "assignee", "status")
        .filter(pk=ticket_id)
        .first()
    )
    if ticket is None:
        logger.warning("Ticket #%s không tồn tại khi chạy task gửi email.", ticket_id)
        return False

    recipients = {
        email
        for email in [
            ticket.created_by.email,
            ticket.assignee.email if ticket.assignee else "",
        ]
        if email
    }
    if not recipients:
        logger.info("Ticket #%s không có email người nhận hợp lệ.", ticket_id)
        return False

    assignee_name = str(ticket.assignee) if ticket.assignee else "Chưa gán"
    subject = f"[Mini TicketDesk] Ticket #{ticket.pk} ({ticket.status.name}) — {event_type}"
    message = (
        f"Ticket #{ticket.pk}: {ticket.title}\n"
        f"Trạng thái hiện tại: {ticket.status.name}\n"
        f"Người phụ trách: {assignee_name}\n"
    )
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=sorted(recipients),
    )
    logger.info(
        "Đã gửi email thông báo (%s) cho Ticket #%s tới %d người nhận.",
        event_type,
        ticket.pk,
        len(recipients),
    )
    return True


@shared_task(autoretry_for=(OSError,), retry_backoff=True, max_retries=3)
def remind_overdue_tickets() -> int:
    """Tác vụ định kỳ Celery Beat (08:00 sáng): quét ticket quá hạn SLA và gửi nhắc Quản lý."""
    now = timezone.now()
    overdue_q = Q(status__name=Status.NEW) & (
        Q(priority__level__gte=3, created_at__lt=now - timedelta(hours=24))
        | Q(created_at__lt=now - timedelta(days=3))
    )
    overdue_tickets = list(
        Ticket.objects.select_related("priority", "category")
        .filter(overdue_q)
        .order_by("created_at")[:50]
    )
    overdue_total = Ticket.objects.filter(overdue_q).count()
    if overdue_total == 0:
        logger.info("Không có ticket nào quá hạn SLA hôm nay.")
        return 0

    manager_emails = list(
        User.objects.filter(role__name=Role.MANAGER, is_active=True)
        .exclude(email="")
        .values_list("email", flat=True)
    )
    if manager_emails:
        lines = [
            f"Cảnh báo: Hiện có {overdue_total} ticket quá hạn SLA cần phân công xử lý:",
            "",
        ]
        for t in overdue_tickets[:20]:
            lines.append(f"- #{t.pk} [{t.priority.name}] {t.title} ({t.category.name})")
        send_mail(
            subject=f"[Mini TicketDesk] Cảnh báo {overdue_total} Ticket quá hạn SLA",
            message="\n".join(lines),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=manager_emails,
        )

    logger.info("Đã quét và nhắc %d ticket quá hạn SLA.", overdue_total)
    return overdue_total


@shared_task
def export_tickets_excel_task(status_filter: str = "", limit: int = 2000) -> str:
    """Xuất báo cáo danh sách Ticket ra file Excel (.xlsx) chạy nền bằng openpyxl."""
    export_dir = Path(settings.MEDIA_ROOT) / "exports"
    export_dir.mkdir(parents=True, exist_ok=True)

    timestamp = timezone.now().strftime("%Y%m%d_%H%M%S")
    filename = f"tickets_report_{timestamp}.xlsx"
    output_path = export_dir / filename

    qs = Ticket.objects.select_related(
        "category", "priority", "status", "created_by", "assignee"
    ).order_by("-created_at")
    if status_filter:
        qs = qs.filter(status__name=status_filter)

    wb = Workbook()
    ws = wb.active
    assert ws is not None
    ws.title = "Tickets Report"

    headers = [
        "Ticket ID",
        "Tiêu đề",
        "Danh mục",
        "Mức ưu tiên",
        "Trạng thái",
        "Người tạo",
        "Phụ trách",
        "Ngày tạo",
        "Ngày giải quyết",
    ]
    ws.append(headers)

    header_fill = PatternFill(start_color="18181F", end_color="18181F", fill_type="solid")
    header_font = Font(bold=True, color="FAFAFA")
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font

    for t in qs[:limit]:
        ws.append(
            [
                t.pk,
                t.title,
                t.category.name,
                t.priority.name,
                t.status.name,
                t.created_by.username,
                t.assignee.username if t.assignee else "Unassigned",
                timezone.localtime(t.created_at).strftime("%Y-%m-%d %H:%M"),
                timezone.localtime(t.resolved_at).strftime("%Y-%m-%d %H:%M")
                if t.resolved_at
                else "",
            ]
        )

    col_widths = [12, 42, 18, 16, 16, 18, 18, 20, 20]
    for idx, width in enumerate(col_widths, start=1):
        col_letter = ws.cell(row=1, column=idx).column_letter
        ws.column_dimensions[col_letter].width = width

    wb.save(output_path)
    relative_path = f"exports/{filename}"
    logger.info("Đã xuất báo cáo Excel thành công: %s", relative_path)
    return relative_path
