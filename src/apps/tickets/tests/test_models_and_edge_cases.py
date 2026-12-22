from datetime import timedelta
from unittest.mock import patch

import pytest
from django.db.models import ProtectedError
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from apps.accounts.models import Role
from apps.tickets.forms import CommentForm, TicketForm
from apps.tickets.models import Status, Ticket, TicketHistory
from apps.tickets.services import assign_ticket, change_ticket_status, get_dashboard_stats

from .factories import (
    AttachmentFactory,
    CategoryFactory,
    CommentFactory,
    DepartmentFactory,
    PriorityFactory,
    RoleFactory,
    StatusFactory,
    TicketFactory,
    UserFactory,
)

pytestmark = pytest.mark.django_db


def test_model_string_representations_and_user_role_fallbacks() -> None:
    # Arrange
    role = RoleFactory(name=Role.AGENT)
    dept = DepartmentFactory(name="Vận hành")
    user_with_role = UserFactory(full_name="Trần Hoàng Nam", role=role, department=dept)
    user_without_role = UserFactory(full_name="", role=None, department=None)
    ticket = TicketFactory(title="Lỗi cáp mạng phòng họp")
    comment = CommentFactory(ticket=ticket, user=user_with_role)
    attachment = AttachmentFactory(ticket=ticket, uploaded_by=user_with_role, file_name="log.txt")
    history = TicketHistory.objects.create(
        ticket=ticket,
        changed_by=user_with_role,
        action="created",
    )

    # Act & Assert
    assert str(role) == Role.AGENT
    assert str(dept) == "Vận hành"
    assert str(user_with_role) == "Trần Hoàng Nam"
    assert user_with_role.is_agent is True
    assert str(user_without_role) == user_without_role.username
    assert user_without_role.role_name == Role.CUSTOMER
    assert user_without_role.is_customer is True
    assert str(ticket.category) == ticket.category.name
    assert f"(L{ticket.priority.level})" in str(ticket.priority)
    assert str(ticket.status) == ticket.status.name
    assert f"#{ticket.pk}" in str(ticket)
    assert f"Ticket #{ticket.pk}" in str(comment)
    assert str(attachment) == "log.txt"
    assert f"Ticket #{ticket.pk}" in str(history)


def test_foreign_key_protect_and_set_null_policies() -> None:
    # Arrange
    agent = UserFactory(role=RoleFactory(name=Role.AGENT))
    ticket = TicketFactory(assignee=agent)

    # Act & Assert: PROTECT blocks deleting Category with existing Ticket
    with pytest.raises(ProtectedError):
        ticket.category.delete()

    # Act & Assert: SET_NULL keeps Ticket intact when assigned Agent is deleted
    agent.delete()
    ticket.refresh_from_db()
    assert ticket.assignee is None


def test_forms_trim_whitespace_and_reject_invalid_inputs() -> None:
    # Arrange
    cat = CategoryFactory()
    prio = PriorityFactory()

    # Act
    short_ticket_form = TicketForm(
        data={
            "title": "   abc  ",
            "description": "Mô tả",
            "category": cat.pk,
            "priority": prio.pk,
        }
    )
    valid_ticket_form = TicketForm(
        data={
            "title": "   Máy chiếu không lên hình   ",
            "description": "Cần kiểm tra dây HDMI",
            "category": cat.pk,
            "priority": prio.pk,
        }
    )
    empty_comment_form = CommentForm(data={"content": "    "})
    valid_comment_form = CommentForm(data={"content": "  Đã xử lý xong  "})

    # Assert
    assert not short_ticket_form.is_valid()
    assert "title" in short_ticket_form.errors
    assert valid_ticket_form.is_valid()
    assert valid_ticket_form.cleaned_data["title"] == "Máy chiếu không lên hình"

    assert not empty_comment_form.is_valid()
    assert valid_comment_form.is_valid()
    assert valid_comment_form.cleaned_data["content"] == "Đã xử lý xong"


def test_service_reassign_and_idempotent_status_transition() -> None:
    # Arrange
    StatusFactory(name=Status.IN_PROGRESS)
    manager = UserFactory(role=RoleFactory(name=Role.MANAGER))
    agent_1 = UserFactory(role=RoleFactory(name=Role.AGENT))
    agent_2 = UserFactory(role=RoleFactory(name=Role.AGENT))
    ticket = TicketFactory()

    # Act: First assignment moves new -> in_progress, second assignment keeps in_progress
    assign_ticket(ticket_id=ticket.pk, agent=agent_1, actor=manager)
    reassigned = assign_ticket(ticket_id=ticket.pk, agent=agent_2, actor=manager)
    noop = change_ticket_status(
        ticket_id=ticket.pk,
        new_status_name=Status.IN_PROGRESS,
        actor=manager,
    )

    # Assert
    assert reassigned.assignee == agent_2
    assert noop.status.name == Status.IN_PROGRESS
    latest_assign = TicketHistory.objects.filter(ticket=ticket, action="assigned").first()
    assert latest_assign is not None
    assert latest_assign.old_value == agent_1.username
    assert latest_assign.new_value == agent_2.username


def test_sla_overdue_threshold_with_mocked_clock() -> None:
    # Arrange: Create a high-priority ticket at t0
    base_time = timezone.now()
    p_high = PriorityFactory(name="Cao", level=3)
    st_new = StatusFactory(name=Status.NEW)
    ticket = TicketFactory(priority=p_high, status=st_new)
    Ticket.objects.filter(pk=ticket.pk).update(created_at=base_time)

    # Act & Assert 1: 23 hours later -> NOT overdue yet
    with patch("apps.tickets.services.timezone.now", return_value=base_time + timedelta(hours=23)):
        assert get_dashboard_stats(use_cache=False)["summary"]["overdue_count"] == 0

    # Act & Assert 2: 25 hours later -> OVERDUE (SLA 24h breached)
    with patch("apps.tickets.services.timezone.now", return_value=base_time + timedelta(hours=25)):
        assert get_dashboard_stats(use_cache=False)["summary"]["overdue_count"] == 1


def test_web_filters_pagination_and_closed_ticket_update_guard(client) -> None:
    # Arrange
    manager = UserFactory(role=RoleFactory(name=Role.MANAGER))
    cat_net = CategoryFactory(name="Hạ tầng mạng")
    prio_high = PriorityFactory(name="Khẩn cấp", level=4)
    st_closed = StatusFactory(name=Status.CLOSED)
    TicketFactory.create_batch(22)
    closed_ticket = TicketFactory(
        title="Sự cố switch tổng",
        category=cat_net,
        priority=prio_high,
        status=st_closed,
    )
    client.force_login(manager)

    # Act: Filter & Paginate
    filtered_resp = client.get(
        reverse("tickets:list"),
        {
            "status": Status.CLOSED,
            "priority": prio_high.pk,
            "category": cat_net.pk,
            "q": "switch",
        },
    )
    paged_resp = client.get(reverse("tickets:list"), {"page": 2})

    # Act: Attempt updating closed ticket via web form
    edit_closed_resp = client.post(
        reverse("tickets:edit", args=[closed_ticket.pk]),
        {
            "title": "Cố tình sửa ticket đã đóng",
            "description": "Không được phép",
            "category": cat_net.pk,
            "priority": prio_high.pk,
        },
    )

    # Assert
    assert filtered_resp.status_code == 200
    assert list(filtered_resp.context["tickets"]) == [closed_ticket]
    assert paged_resp.status_code == 200
    assert len(paged_resp.context["tickets"]) == 3

    assert edit_closed_resp.status_code == 302
    closed_ticket.refresh_from_db()
    assert closed_ticket.title == "Sự cố switch tổng"


def test_api_lookup_endpoints_and_error_edge_cases() -> None:
    # Arrange
    api = APIClient()
    customer = UserFactory(role=RoleFactory(name=Role.CUSTOMER))
    manager = UserFactory(role=RoleFactory(name=Role.MANAGER))
    ticket = TicketFactory(created_by=customer)
    api.force_authenticate(manager)

    # Act & Assert: Lookup endpoints
    assert api.get("/api/categories/").status_code == 200
    assert api.get("/api/priorities/").status_code == 200
    assert api.get("/api/statuses/").status_code == 200

    # Act & Assert: Assign invalid customer role -> 400 invalid_assignee
    bad_assign = api.post(
        f"/api/tickets/{ticket.pk}/assign/",
        {"agent_id": customer.pk},
        format="json",
    )
    assert bad_assign.status_code == 400
    assert bad_assign.data["code"] == "invalid_assignee"

    # Act & Assert: Blank comment -> 400
    blank_comment = api.post(
        f"/api/tickets/{ticket.pk}/comments/",
        {"content": "   "},
        format="json",
    )
    assert blank_comment.status_code == 400

    # Act & Assert: Histories endpoint returns records
    TicketHistory.objects.create(ticket=ticket, changed_by=manager, action="created")
    hist_resp = api.get(f"/api/tickets/{ticket.pk}/histories/")
    assert hist_resp.status_code == 200
    assert len(hist_resp.data) == 1
