from datetime import timedelta
from pathlib import Path

import pytest
from django.core import mail
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from django.utils import timezone
from openpyxl import load_workbook
from rest_framework.test import APIClient

from apps.accounts.models import Role
from apps.tickets.models import Status, Ticket
from apps.tickets.services import (
    DASHBOARD_STATS_CACHE_KEY,
    assign_ticket,
    change_ticket_status,
    get_dashboard_stats,
)
from apps.tickets.tasks import (
    export_tickets_excel_task,
    notify_ticket_updated,
    remind_overdue_tickets,
)

from .factories import PriorityFactory, RoleFactory, StatusFactory, TicketFactory, UserFactory


@pytest.mark.django_db(transaction=True)
def test_on_commit_sends_email_and_invalidates_dashboard_cache(tmp_path: Path, settings) -> None:
    # Arrange
    settings.MEDIA_ROOT = tmp_path
    cache.clear()
    mail.outbox.clear()
    StatusFactory(name=Status.IN_PROGRESS)
    StatusFactory(name=Status.RESOLVED)
    customer = UserFactory(email="customer@ticketdesk.local", role=RoleFactory(name=Role.CUSTOMER))
    agent = UserFactory(email="agent@ticketdesk.local", role=RoleFactory(name=Role.AGENT))
    manager = UserFactory(email="manager@ticketdesk.local", role=RoleFactory(name=Role.MANAGER))
    ticket = TicketFactory(created_by=customer)

    # Prime cache before mutation
    initial_stats = get_dashboard_stats()
    assert initial_stats["summary"]["in_progress_count"] == 0
    assert cache.get(DASHBOARD_STATS_CACHE_KEY) is not None

    # Act: assign_ticket commits transaction -> triggers on_commit email + cache invalidation
    assign_ticket(ticket_id=ticket.pk, agent=agent, actor=manager)

    # Assert
    assert cache.get(DASHBOARD_STATS_CACHE_KEY) is None
    assert len(mail.outbox) == 1
    assert "customer@ticketdesk.local" in mail.outbox[0].to
    assert "agent@ticketdesk.local" in mail.outbox[0].to

    # Act 2: change_ticket_status triggers second email notification
    change_ticket_status(ticket_id=ticket.pk, new_status_name=Status.RESOLVED, actor=agent)
    assert len(mail.outbox) == 2


@pytest.mark.django_db
def test_notify_task_handles_missing_ticket_gracefully() -> None:
    assert notify_ticket_updated(999_999, "assigned") is False


@pytest.mark.django_db
def test_celery_beat_remind_overdue_tickets_sends_alert_to_managers() -> None:
    # Arrange
    mail.outbox.clear()
    UserFactory(email="mgr@ticketdesk.local", role=RoleFactory(name=Role.MANAGER))
    p_high = PriorityFactory(name="Cao", level=3)
    st_new = StatusFactory(name=Status.NEW)

    # No overdue tickets yet
    assert remind_overdue_tickets() == 0
    assert len(mail.outbox) == 0

    # Create overdue high-priority ticket (> 24h)
    overdue_ticket = TicketFactory(priority=p_high, status=st_new)
    Ticket.objects.filter(pk=overdue_ticket.pk).update(
        created_at=timezone.now() - timedelta(hours=30)
    )

    # Act
    overdue_count = remind_overdue_tickets()

    # Assert
    assert overdue_count == 1
    assert len(mail.outbox) == 1
    assert mail.outbox[0].to == ["mgr@ticketdesk.local"]


@pytest.mark.django_db
def test_export_excel_task_and_api_and_web_download(tmp_path: Path, settings, client) -> None:
    # Arrange
    settings.MEDIA_ROOT = tmp_path
    manager = UserFactory(role=RoleFactory(name=Role.MANAGER))
    agent = UserFactory(role=RoleFactory(name=Role.AGENT))
    TicketFactory(title="Máy chủ nội bộ quá tải RAM")

    # Act 1: Direct Celery task generates valid .xlsx workbook
    rel_path = export_tickets_excel_task()
    xlsx_file = tmp_path / rel_path
    assert xlsx_file.is_file()
    wb = load_workbook(xlsx_file)
    ws = wb["Tickets Report"]
    assert ws.max_row == 2
    assert ws.cell(row=2, column=2).value == "Máy chủ nội bộ quá tải RAM"

    # Act 2: API endpoint restricted to Manager (202 Accepted)
    api = APIClient()
    api.force_authenticate(agent)
    assert api.post("/api/reports/export/", {}, format="json").status_code == 403

    api.force_authenticate(manager)
    api_resp = api.post("/api/reports/export/", {"status": Status.NEW}, format="json")
    assert api_resp.status_code == 202
    assert api_resp.data["status"] == "queued"
    assert "download_url" in api_resp.data

    # Act 3: Web export view restricted to Manager
    client.force_login(agent)
    assert client.get(reverse("tickets:export_excel")).status_code == 403

    client.force_login(manager)
    web_resp = client.get(reverse("tickets:export_excel"))
    assert web_resp.status_code == 200
    assert (
        web_resp["Content-Type"]
        == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    web_resp.close()


@pytest.mark.django_db
def test_attachment_upload_whitelist_size_limit_and_closed_guard(
    tmp_path: Path, settings, client
) -> None:
    # Arrange
    settings.MEDIA_ROOT = tmp_path
    customer = UserFactory(role=RoleFactory(name=Role.CUSTOMER))
    other_customer = UserFactory(role=RoleFactory(name=Role.CUSTOMER))
    st_closed = StatusFactory(name=Status.CLOSED)
    ticket = TicketFactory(created_by=customer)
    other_ticket = TicketFactory(created_by=other_customer)
    closed_ticket = TicketFactory(created_by=customer, status=st_closed)

    api = APIClient()
    api.force_authenticate(customer)

    # Act & Assert 1: Valid PNG upload succeeds (201)
    valid_png = SimpleUploadedFile("error_screen.png", b"\x89PNG\r\n\x1a\nvalid", "image/png")
    ok_resp = api.post(
        f"/api/tickets/{ticket.pk}/attachments/",
        {"file": valid_png},
        format="multipart",
    )
    assert ok_resp.status_code == 201
    assert ok_resp.data["file_name"] == "error_screen.png"

    list_att = api.get(f"/api/tickets/{ticket.pk}/attachments/")
    assert list_att.status_code == 200
    assert len(list_att.data) == 1

    # Act & Assert 2: Disallowed .exe extension rejected (400)
    bad_ext = SimpleUploadedFile("malware.exe", b"MZ-payload", "application/octet-stream")
    ext_resp = api.post(
        f"/api/tickets/{ticket.pk}/attachments/",
        {"file": bad_ext},
        format="multipart",
    )
    assert ext_resp.status_code == 400
    assert ext_resp.data["code"] == "invalid_attachment"

    # Act & Assert 3: File > 5 MB rejected (400)
    oversized = SimpleUploadedFile(
        "huge_report.pdf",
        b"a" * (5 * 1024 * 1024 + 10),
        "application/pdf",
    )
    size_resp = api.post(
        f"/api/tickets/{ticket.pk}/attachments/",
        {"file": oversized},
        format="multipart",
    )
    assert size_resp.status_code == 400
    assert "5 MB" in size_resp.data["detail"]

    # Act & Assert 4: Upload to closed ticket returns 409 Conflict
    pdf_for_closed = SimpleUploadedFile("note.pdf", b"%PDF-1.4", "application/pdf")
    closed_resp = api.post(
        f"/api/tickets/{closed_ticket.pk}/attachments/",
        {"file": pdf_for_closed},
        format="multipart",
    )
    assert closed_resp.status_code == 409

    # Act & Assert 5: IDOR protection on others' ticket attachments returns 404
    idor_file = SimpleUploadedFile("leak.png", b"1234", "image/png")
    assert (
        api.post(
            f"/api/tickets/{other_ticket.pk}/attachments/",
            {"file": idor_file},
            format="multipart",
        ).status_code
        == 404
    )

    # Act & Assert 6: Web form upload works end-to-end
    client.force_login(customer)
    web_doc = SimpleUploadedFile("guide.docx", b"PK-docx-content", "application/vnd.ms-word")
    web_up = client.post(
        reverse("tickets:upload_attachment", args=[ticket.pk]),
        {"file": web_doc},
    )
    assert web_up.status_code == 302
    assert ticket.attachments.count() == 2


@pytest.mark.django_db
def test_dashboard_redis_cache_hit_avoids_recomputing() -> None:
    # Arrange
    cache.clear()
    TicketFactory.create_batch(3)

    # Act: First call populates cache, second call reads from cache
    first = get_dashboard_stats(use_cache=True)
    Ticket.objects.all().delete()  # mutate directly bypassing service invalidation
    cached = get_dashboard_stats(use_cache=True)
    fresh = get_dashboard_stats(use_cache=False)

    # Assert
    assert first["summary"]["total"] == 3
    assert cached["summary"]["total"] == 3
    assert fresh["summary"]["total"] == 0
