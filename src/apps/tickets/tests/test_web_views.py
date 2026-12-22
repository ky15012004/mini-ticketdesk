import pytest
from django.urls import reverse

from apps.accounts.models import Department, Role, User
from apps.tickets.models import Category, Comment, Priority, Status, Ticket, TicketHistory

pytestmark = pytest.mark.django_db


@pytest.fixture
def base_data():
    customer_role = Role.objects.create(name=Role.CUSTOMER)
    agent_role = Role.objects.create(name=Role.AGENT)
    manager_role = Role.objects.create(name=Role.MANAGER)
    dept = Department.objects.create(name="IT Support")

    c1 = User.objects.create_user(
        "c1", "c1@example.com", "pass1234", role=customer_role, department=dept
    )
    c2 = User.objects.create_user(
        "c2", "c2@example.com", "pass1234", role=customer_role, department=dept
    )
    agent = User.objects.create_user(
        "agent1", "a@example.com", "pass1234", role=agent_role, department=dept
    )
    manager = User.objects.create_user(
        "mgr1", "m@example.com", "pass1234", role=manager_role, department=dept
    )

    cat = Category.objects.create(name="Phần cứng")
    prio = Priority.objects.create(name="Cao", level=3)
    st_new = Status.objects.create(name=Status.NEW)

    t1 = Ticket.objects.create(
        title="Máy in tầng 3 hỏng",
        description="Kẹt giấy",
        created_by=c1,
        category=cat,
        priority=prio,
        status=st_new,
    )
    t2 = Ticket.objects.create(
        title="Mất mạng phòng nhân sự",
        description="Không vào được internet",
        created_by=c2,
        category=cat,
        priority=prio,
        status=st_new,
    )
    return {
        "c1": c1,
        "c2": c2,
        "agent": agent,
        "manager": manager,
        "cat": cat,
        "prio": prio,
        "t1": t1,
        "t2": t2,
    }


def test_ticket_list_requires_login(client) -> None:
    resp = client.get(reverse("tickets:list"))
    assert resp.status_code == 302
    assert "/accounts/login/" in resp.url


def test_customer_only_sees_own_tickets_and_blocks_idor(client, base_data) -> None:
    client.force_login(base_data["c1"])

    list_resp = client.get(reverse("tickets:list"))
    assert list_resp.status_code == 200
    assert list(list_resp.context["tickets"]) == [base_data["t1"]]

    other_detail = client.get(reverse("tickets:detail", args=[base_data["t2"].pk]))
    assert other_detail.status_code == 404


def test_agent_sees_all_tickets(client, base_data) -> None:
    client.force_login(base_data["agent"])
    resp = client.get(reverse("tickets:list"))
    assert resp.status_code == 200
    assert resp.context["tickets"].count() == 2


def test_create_ticket_sets_creator_status_and_history(client, base_data) -> None:
    client.force_login(base_data["c1"])
    resp = client.post(
        reverse("tickets:create"),
        {
            "title": "Lỗi đăng nhập phần mềm kế toán",
            "description": "Báo sai mật khẩu dù vừa đổi",
            "category": base_data["cat"].pk,
            "priority": base_data["prio"].pk,
        },
    )
    assert resp.status_code == 302
    created = Ticket.objects.get(title="Lỗi đăng nhập phần mềm kế toán")
    assert created.created_by == base_data["c1"]
    assert created.status.name == Status.NEW
    assert TicketHistory.objects.filter(ticket=created, action="created").exists()


def test_only_manager_can_delete_ticket(client, base_data) -> None:
    client.force_login(base_data["agent"])
    assert client.post(reverse("tickets:delete", args=[base_data["t1"].pk])).status_code == 403

    client.force_login(base_data["manager"])
    assert client.post(reverse("tickets:delete", args=[base_data["t1"].pk])).status_code == 302
    assert not Ticket.objects.filter(pk=base_data["t1"].pk).exists()


def test_add_comment_and_block_comment_on_others_ticket(client, base_data) -> None:
    client.force_login(base_data["c1"])

    ok_resp = client.post(
        reverse("tickets:add_comment", args=[base_data["t1"].pk]),
        {"content": "Nhờ IT hỗ trợ sớm giúp mình"},
    )
    assert ok_resp.status_code == 302
    assert Comment.objects.filter(ticket=base_data["t1"], user=base_data["c1"]).count() == 1

    idor_resp = client.post(
        reverse("tickets:add_comment", args=[base_data["t2"].pk]),
        {"content": "Bình luận trái phép"},
    )
    assert idor_resp.status_code == 404


def test_admin_panel_uses_unified_ticketdesk_theme(client, base_data) -> None:
    mgr = base_data["manager"]
    mgr.is_staff = True
    mgr.is_superuser = True
    mgr.save()

    client.force_login(mgr)
    resp = client.get("/admin/")
    assert resp.status_code == 200
    html = resp.content.decode("utf-8")
    assert "admin_ticketdesk.css" in html
    assert "Admin Console" in html
