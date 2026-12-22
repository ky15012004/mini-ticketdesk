from datetime import timedelta

import pytest
from django.db import IntegrityError
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import Department, Role, User
from apps.tickets.models import Category, Priority, Status, Ticket, TicketHistory
from apps.tickets.services import (
    InvalidAssigneeError,
    TicketClosedError,
    assign_ticket,
    change_ticket_status,
    get_dashboard_stats,
)

pytestmark = pytest.mark.django_db


@pytest.fixture
def setup_domain():
    r_cust = Role.objects.create(name=Role.CUSTOMER)
    r_agent = Role.objects.create(name=Role.AGENT)
    r_mgr = Role.objects.create(name=Role.MANAGER)
    dept = Department.objects.create(name="IT")

    customer = User.objects.create_user(
        "cust", "c@test.local", "pass1234", role=r_cust, department=dept
    )
    agent = User.objects.create_user(
        "ag", "a@test.local", "pass1234", role=r_agent, department=dept
    )
    manager = User.objects.create_user(
        "mgr", "m@test.local", "pass1234", role=r_mgr, department=dept
    )

    cat = Category.objects.create(name="Mạng")
    p_low = Priority.objects.create(name="Thấp", level=1)
    p_high = Priority.objects.create(name="Cao", level=3)

    st_new = Status.objects.create(name=Status.NEW)
    st_prog = Status.objects.create(name=Status.IN_PROGRESS)
    st_res = Status.objects.create(name=Status.RESOLVED)
    st_closed = Status.objects.create(name=Status.CLOSED)

    ticket = Ticket.objects.create(
        title="Sự cố mất kết nối Wi-Fi",
        description="Không vào mạng được",
        created_by=customer,
        category=cat,
        priority=p_high,
        status=st_new,
    )
    return {
        "customer": customer,
        "agent": agent,
        "manager": manager,
        "cat": cat,
        "p_low": p_low,
        "p_high": p_high,
        "st_new": st_new,
        "st_prog": st_prog,
        "st_res": st_res,
        "st_closed": st_closed,
        "ticket": ticket,
    }


def test_assign_ticket_updates_assignee_status_and_history(setup_domain) -> None:
    ticket = setup_domain["ticket"]
    agent = setup_domain["agent"]
    manager = setup_domain["manager"]

    updated = assign_ticket(ticket_id=ticket.pk, agent=agent, actor=manager)

    assert updated.assignee == agent
    assert updated.status.name == Status.IN_PROGRESS
    assert TicketHistory.objects.filter(ticket=ticket, action="assigned").exists()


def test_assign_ticket_rejects_closed_ticket_and_customer_assignee(setup_domain) -> None:
    ticket = setup_domain["ticket"]
    with pytest.raises(InvalidAssigneeError):
        assign_ticket(ticket_id=ticket.pk, agent=setup_domain["customer"])

    change_ticket_status(
        ticket_id=ticket.pk,
        new_status_name=Status.CLOSED,
        actor=setup_domain["manager"],
    )
    with pytest.raises(TicketClosedError):
        assign_ticket(ticket_id=ticket.pk, agent=setup_domain["agent"])


def test_change_ticket_status_sets_resolved_and_closed_timestamps(setup_domain) -> None:
    ticket = setup_domain["ticket"]
    resolved = change_ticket_status(
        ticket_id=ticket.pk,
        new_status_name=Status.RESOLVED,
        actor=setup_domain["agent"],
    )
    assert resolved.resolved_at is not None

    closed = change_ticket_status(
        ticket_id=ticket.pk,
        new_status_name=Status.CLOSED,
        actor=setup_domain["manager"],
    )
    assert closed.closed_at is not None


def test_empty_title_violates_db_check_constraint(setup_domain) -> None:
    with pytest.raises(IntegrityError):
        Ticket.objects.create(
            title="",
            description="Tiêu đề rỗng",
            created_by=setup_domain["customer"],
            category=setup_domain["cat"],
            priority=setup_domain["p_low"],
            status=setup_domain["st_new"],
        )


def test_dashboard_stats_counts_overdue_and_f_expression(setup_domain) -> None:
    old_ticket = setup_domain["ticket"]
    Ticket.objects.filter(pk=old_ticket.pk).update(
        created_at=timezone.now() - timedelta(hours=30),
    )

    t2 = Ticket.objects.create(
        title="Sự cố xử lý mất hơn 1 ngày",
        description="Test F expression",
        created_by=setup_domain["customer"],
        assignee=setup_domain["agent"],
        category=setup_domain["cat"],
        priority=setup_domain["p_low"],
        status=setup_domain["st_res"],
    )
    now = timezone.now()
    Ticket.objects.filter(pk=t2.pk).update(
        created_at=now - timedelta(hours=40),
        resolved_at=now - timedelta(hours=5),
    )

    stats = get_dashboard_stats()
    assert stats["summary"]["total"] == 2
    assert stats["summary"]["overdue_count"] == 1
    assert stats["summary"]["resolved_over_24h"] == 1


def test_dashboard_and_workflow_web_permissions(client, setup_domain) -> None:
    ticket = setup_domain["ticket"]

    # Customer cannot view dashboard or assign
    client.force_login(setup_domain["customer"])
    assert client.get(reverse("tickets:dashboard")).status_code == 403

    # Agent can view dashboard, cannot assign or close
    client.force_login(setup_domain["agent"])
    assert client.get(reverse("tickets:dashboard")).status_code == 200
    assert (
        client.post(
            reverse("tickets:assign", args=[ticket.pk]),
            {"agent_id": setup_domain["agent"].pk},
        ).status_code
        == 403
    )
    assert (
        client.post(
            reverse("tickets:change_status", args=[ticket.pk]),
            {"status": Status.CLOSED},
        ).status_code
        == 403
    )

    # Manager can assign and close
    client.force_login(setup_domain["manager"])
    assign_resp = client.post(
        reverse("tickets:assign", args=[ticket.pk]),
        {"agent_id": setup_domain["agent"].pk},
    )
    assert assign_resp.status_code == 302
    ticket.refresh_from_db()
    assert ticket.assignee == setup_domain["agent"]
