import pytest
from rest_framework.test import APIClient

from apps.accounts.models import Department, Role, User
from apps.tickets.models import Category, Priority, Status, Ticket

pytestmark = pytest.mark.django_db


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.fixture
def api_env():
    r_cust = Role.objects.create(name=Role.CUSTOMER)
    r_agent = Role.objects.create(name=Role.AGENT)
    r_mgr = Role.objects.create(name=Role.MANAGER)
    dept = Department.objects.create(name="IT Support")

    c1 = User.objects.create_user(
        "khach_a", "a@test.local", "pass1234", role=r_cust, department=dept
    )
    c2 = User.objects.create_user(
        "khach_b", "b@test.local", "pass1234", role=r_cust, department=dept
    )
    agent = User.objects.create_user(
        "agent_01", "ag@test.local", "pass1234", role=r_agent, department=dept
    )
    manager = User.objects.create_user(
        "mgr_01", "mgr@test.local", "pass1234", role=r_mgr, department=dept
    )

    cat_hw = Category.objects.create(name="Phần cứng")
    cat_net = Category.objects.create(name="Mạng")
    p_low = Priority.objects.create(name="Thấp", level=1)
    p_high = Priority.objects.create(name="Cao", level=3)

    st_new = Status.objects.create(name=Status.NEW)
    Status.objects.create(name=Status.IN_PROGRESS)
    Status.objects.create(name=Status.RESOLVED)
    Status.objects.create(name=Status.CLOSED)

    t1 = Ticket.objects.create(
        title="Máy in tầng 2 không kéo giấy",
        description="Kẹt khay dưới",
        created_by=c1,
        category=cat_hw,
        priority=p_high,
        status=st_new,
    )
    t2 = Ticket.objects.create(
        title="Mất kết nối VPN chi nhánh Đà Nẵng",
        description="Lỗi chứng chỉ",
        created_by=c2,
        category=cat_net,
        priority=p_low,
        status=st_new,
    )
    return {
        "c1": c1,
        "c2": c2,
        "agent": agent,
        "manager": manager,
        "cat_hw": cat_hw,
        "cat_net": cat_net,
        "p_low": p_low,
        "p_high": p_high,
        "t1": t1,
        "t2": t2,
    }


def test_unauthenticated_requests_return_401(api_client: APIClient) -> None:
    assert api_client.get("/api/tickets/").status_code == 401
    assert api_client.post("/api/tickets/", {"title": "Máy in hỏng"}).status_code == 401


def test_jwt_obtain_refresh_and_me_profile(api_client: APIClient, api_env) -> None:
    token_resp = api_client.post(
        "/api/token/",
        {"username": "khach_a", "password": "pass1234"},
        format="json",
    )
    assert token_resp.status_code == 200
    access = token_resp.data["access"]
    refresh = token_resp.data["refresh"]

    refresh_resp = api_client.post("/api/token/refresh/", {"refresh": refresh}, format="json")
    assert refresh_resp.status_code == 200
    assert "access" in refresh_resp.data

    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
    me_resp = api_client.get("/api/auth/me/")
    assert me_resp.status_code == 200
    assert me_resp.data["username"] == "khach_a"
    assert me_resp.data["role"] == Role.CUSTOMER


def test_customer_isolation_and_anti_idor_404(api_client: APIClient, api_env) -> None:
    api_client.force_authenticate(api_env["c1"])

    list_resp = api_client.get("/api/tickets/")
    assert list_resp.status_code == 200
    assert list_resp.data["count"] == 1
    assert list_resp.data["results"][0]["id"] == api_env["t1"].pk

    other_id = api_env["t2"].pk
    assert api_client.get(f"/api/tickets/{other_id}/").status_code == 404
    assert (
        api_client.patch(
            f"/api/tickets/{other_id}/", {"title": "Sửa trộm"}, format="json"
        ).status_code
        == 404
    )
    assert (
        api_client.post(
            f"/api/tickets/{other_id}/comments/",
            {"content": "Bình luận trộm"},
            format="json",
        ).status_code
        == 404
    )


def test_create_ticket_validation_and_mass_assignment_protection(
    api_client: APIClient, api_env
) -> None:
    api_client.force_authenticate(api_env["c1"])

    bad_resp = api_client.post(
        "/api/tickets/",
        {
            "title": "Lỗi",
            "description": "Tiêu đề quá ngắn",
            "category": api_env["cat_hw"].pk,
            "priority": api_env["p_high"].pk,
        },
        format="json",
    )
    assert bad_resp.status_code == 400

    ok_resp = api_client.post(
        "/api/tickets/",
        {
            "title": "Laptop không nhận sạc USB-C",
            "description": "Cắm sạc không lên đèn",
            "category": api_env["cat_hw"].pk,
            "priority": api_env["p_high"].pk,
            "status": "closed",
            "assignee": "agent_01",
        },
        format="json",
    )
    assert ok_resp.status_code == 201
    assert ok_resp.data["created_by"] == "khach_a"
    assert ok_resp.data["status"] == Status.NEW
    assert ok_resp.data["assignee"] is None


def test_assign_and_close_permissions_and_409_conflict(api_client: APIClient, api_env) -> None:
    ticket_id = api_env["t1"].pk
    agent = api_env["agent"]

    # Agent cannot assign or close
    api_client.force_authenticate(agent)
    assert (
        api_client.post(
            f"/api/tickets/{ticket_id}/assign/",
            {"agent_id": agent.pk},
            format="json",
        ).status_code
        == 403
    )
    assert api_client.post(f"/api/tickets/{ticket_id}/close/").status_code == 403

    # Manager assigns then closes
    api_client.force_authenticate(api_env["manager"])
    assign_resp = api_client.post(
        f"/api/tickets/{ticket_id}/assign/",
        {"agent_id": agent.pk},
        format="json",
    )
    assert assign_resp.status_code == 200
    assert assign_resp.data["assignee"] == "agent_01"
    assert assign_resp.data["status"] == Status.IN_PROGRESS

    close_resp = api_client.post(f"/api/tickets/{ticket_id}/close/")
    assert close_resp.status_code == 200
    assert close_resp.data["status"] == Status.CLOSED

    # Closed ticket blocks re-assign, re-close, and PATCH with 409 Conflict
    conflict_assign = api_client.post(
        f"/api/tickets/{ticket_id}/assign/",
        {"agent_id": agent.pk},
        format="json",
    )
    assert conflict_assign.status_code == 409
    assert conflict_assign.data["code"] == "ticket_closed"

    assert api_client.post(f"/api/tickets/{ticket_id}/close/").status_code == 409
    assert (
        api_client.patch(
            f"/api/tickets/{ticket_id}/",
            {"title": "Đổi tiêu đề sau khi đóng"},
            format="json",
        ).status_code
        == 409
    )


def test_delete_ticket_restricted_to_manager(api_client: APIClient, api_env) -> None:
    ticket_id = api_env["t1"].pk

    api_client.force_authenticate(api_env["agent"])
    assert api_client.delete(f"/api/tickets/{ticket_id}/").status_code == 403

    api_client.force_authenticate(api_env["manager"])
    assert api_client.delete(f"/api/tickets/{ticket_id}/").status_code == 204


def test_filtering_searching_comments_and_histories(api_client: APIClient, api_env) -> None:
    api_client.force_authenticate(api_env["agent"])

    search_resp = api_client.get("/api/tickets/?status=new&search=Đà Nẵng")
    assert search_resp.status_code == 200
    assert search_resp.data["count"] == 1
    assert search_resp.data["results"][0]["id"] == api_env["t2"].pk

    t1_id = api_env["t1"].pk
    c_post = api_client.post(
        f"/api/tickets/{t1_id}/comments/",
        {"content": "Đang kiểm tra phần cứng máy in"},
        format="json",
    )
    assert c_post.status_code == 201

    c_list = api_client.get(f"/api/tickets/{t1_id}/comments/")
    assert c_list.status_code == 200
    assert len(c_list.data) == 1


def test_dashboard_stats_and_openapi_swagger_endpoints(api_client: APIClient, api_env) -> None:
    api_client.force_authenticate(api_env["c1"])
    assert api_client.get("/api/dashboard/stats/").status_code == 403

    api_client.force_authenticate(api_env["manager"])
    stats_resp = api_client.get("/api/dashboard/stats/")
    assert stats_resp.status_code == 200
    assert stats_resp.data["summary"]["total"] == 2

    assert api_client.get("/api/schema/").status_code == 200
    assert api_client.get("/api/docs/").status_code == 200
