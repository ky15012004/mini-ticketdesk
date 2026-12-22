from __future__ import annotations

import pytest
from django.test import RequestFactory
from django.urls import reverse

from apps.accounts.models import Role
from apps.tickets.models import Comment, Status
from apps.tickets.templatetags.ticket_tags import (
    priority_badge_class,
    querystring_page,
    status_label,
)

from .factories import (
    CategoryFactory,
    PriorityFactory,
    RoleFactory,
    StatusFactory,
    TicketFactory,
    UserFactory,
)

pytestmark = pytest.mark.django_db


def test_custom_template_tags_and_filters() -> None:
    # Arrange
    rf = RequestFactory()
    req = rf.get("/", {"q": "vpn", "status": "new", "page": "1"})

    # Act & Assert: status_label & priority_badge_class
    assert status_label("new") == "Mới"
    assert status_label("in_progress") == "Đang xử lý"
    assert status_label("resolved") == "Đã xử lý"
    assert status_label("closed") == "Đã đóng"
    assert status_label("custom") == "custom"

    assert priority_badge_class(3) == "prio-high"
    assert priority_badge_class(2) == "prio-medium"
    assert priority_badge_class(1) == "prio-low"
    assert priority_badge_class(None) == "prio-low"

    # Act & Assert: querystring_page with and without request
    qs_with_req = querystring_page({"request": req}, 2)
    assert "q=vpn" in qs_with_req
    assert "status=new" in qs_with_req
    assert "page=2" in qs_with_req
    assert querystring_page({}, 3) == "?page=3"


def test_base_layout_includes_htmx_csrf_header_and_frontend_assets(client) -> None:
    # Arrange
    user = UserFactory(role=RoleFactory(name=Role.AGENT))
    client.force_login(user)

    # Act
    resp = client.get(reverse("tickets:dashboard"))
    html = resp.content.decode("utf-8")

    # Assert
    assert resp.status_code == 200
    assert "htmx.org@2.0.3" in html
    assert "X-CSRFToken" in html
    assert "js/ticketdesk.js" in html
    assert 'id="sidebar-toggle"' in html
    assert 'id="btn-refresh-stats"' in html


def test_htmx_live_search_returns_table_partial_only(client) -> None:
    # Arrange
    agent = UserFactory(role=RoleFactory(name=Role.AGENT))
    cat = CategoryFactory(name="Bảo mật")
    prio = PriorityFactory(name="Cao", level=3)
    st_new = StatusFactory(name=Status.NEW)
    TicketFactory.create_batch(
        20,
        title="Yêu cầu chứng chỉ phụ",
        category=cat,
        priority=prio,
        status=st_new,
    )
    matched = TicketFactory(
        title="Sự cố máy chủ VPN",
        description="Không kết nối được chứng chỉ nội bộ",
        category=cat,
        priority=prio,
        status=st_new,
    )
    unmatched = TicketFactory(
        title="Xin cấp chuột không dây",
        description="Phòng kế toán",
        category=cat,
        priority=prio,
        status=st_new,
    )
    client.force_login(agent)

    # Act 1: HTMX search matching description keyword
    htmx_resp = client.get(
        reverse("tickets:list"),
        {"q": "chứng chỉ"},
        headers={"HX-Request": "true"},
    )
    partial_html = htmx_resp.content.decode("utf-8")

    # Assert 1: Partial HTML only (no full document shell), includes pagination with hx-get
    assert htmx_resp.status_code == 200
    assert "<!doctype html>" not in partial_html.lower()
    assert 'id="app-sidebar"' not in partial_html
    assert matched.title in partial_html
    assert unmatched.title not in partial_html
    assert 'hx-target="#ticket-table"' in partial_html
    assert "q=ch%E1%BB%A9ng+ch%E1%BB%89" in partial_html

    # Act 2: Full page GET still renders full layout
    full_resp = client.get(reverse("tickets:list"))
    full_html = full_resp.content.decode("utf-8")
    assert "<!doctype html>" in full_html.lower()
    assert 'id="ticket-filter-form"' in full_html


def test_htmx_assign_and_close_update_workflow_with_oob_swaps(client) -> None:
    # Arrange
    StatusFactory(name=Status.IN_PROGRESS)
    StatusFactory(name=Status.CLOSED)
    manager = UserFactory(role=RoleFactory(name=Role.MANAGER))
    agent = UserFactory(username="nhanvien_htmx", role=RoleFactory(name=Role.AGENT))
    ticket = TicketFactory(status=StatusFactory(name=Status.NEW))
    client.force_login(manager)

    # Act 1: Assign ticket via HTMX POST
    assign_resp = client.post(
        reverse("tickets:assign", args=[ticket.pk]),
        {"agent_id": agent.pk},
        headers={"HX-Request": "true"},
    )
    assign_html = assign_resp.content.decode("utf-8")

    # Assert 1: Partial rendered (200) with OOB meta summary & flash message
    assert assign_resp.status_code == 200
    assert 'id="ticket-workflow-zone"' in assign_html
    assert 'id="ticket-meta-summary"' in assign_html
    assert 'hx-swap-oob="true"' in assign_html
    assert "nhanvien_htmx" in assign_html
    assert "Đang xử lý" in assign_html

    # Act 2: Close ticket via HTMX POST
    close_resp = client.post(
        reverse("tickets:change_status", args=[ticket.pk]),
        {"status": Status.CLOSED},
        headers={"HX-Request": "true"},
    )
    close_html = close_resp.content.decode("utf-8")

    # Assert 2: Edit button removed in OOB header actions and workflow locked
    assert close_resp.status_code == 200
    assert "Mọi thay đổi phân công và trạng thái đã bị khóa" in close_html
    assert "Chỉnh sửa" not in close_html

    # Act 3: Attempting HTMX assign on closed ticket shows OOB error flash
    err_resp = client.post(
        reverse("tickets:assign", args=[ticket.pk]),
        {"agent_id": agent.pk},
        headers={"HX-Request": "true"},
    )
    assert err_resp.status_code == 200
    assert "td-alert-error" in err_resp.content.decode("utf-8")


def test_htmx_comments_submission_validation_and_closed_guard(client) -> None:
    # Arrange
    customer = UserFactory(role=RoleFactory(name=Role.CUSTOMER))
    st_closed = StatusFactory(name=Status.CLOSED)
    open_ticket = TicketFactory(created_by=customer)
    closed_ticket = TicketFactory(created_by=customer, status=st_closed)
    client.force_login(customer)

    # Act 1: Submit valid comment via HTMX
    ok_resp = client.post(
        reverse("tickets:add_comment", args=[open_ticket.pk]),
        {"content": "Đã bổ sung ảnh chụp màn hình qua HTMX"},
        headers={"HX-Request": "true"},
    )
    ok_html = ok_resp.content.decode("utf-8")

    # Assert 1
    assert ok_resp.status_code == 200
    assert 'id="ticket-comments-panel"' in ok_html
    assert "Đã bổ sung ảnh chụp màn hình qua HTMX" in ok_html
    assert Comment.objects.filter(ticket=open_ticket).count() == 1

    # Act 2: Submit blank comment via HTMX -> returns inline error without creating row
    bad_resp = client.post(
        reverse("tickets:add_comment", args=[open_ticket.pk]),
        {"content": "   "},
        headers={"HX-Request": "true"},
    )
    assert bad_resp.status_code == 200
    assert "td-error" in bad_resp.content.decode("utf-8")
    assert Comment.objects.filter(ticket=open_ticket).count() == 1

    # Act 3: Commenting on closed ticket blocked for both HTMX and standard POST
    closed_htmx = client.post(
        reverse("tickets:add_comment", args=[closed_ticket.pk]),
        {"content": "Cố bình luận vào ticket đã đóng"},
        headers={"HX-Request": "true"},
    )
    closed_std = client.post(
        reverse("tickets:add_comment", args=[closed_ticket.pk]),
        {"content": "Cố bình luận không qua HTMX"},
    )
    assert closed_htmx.status_code == 200
    assert "không thể thêm bình luận" in closed_htmx.content.decode("utf-8")
    assert closed_std.status_code == 302
    assert Comment.objects.filter(ticket=closed_ticket).count() == 0
