from django.core.management.base import BaseCommand

from apps.accounts.models import Department, Role, User
from apps.tickets.models import Category, Comment, Priority, Status, Ticket, TicketHistory


class Command(BaseCommand):
    help = "Tạo dữ liệu danh mục, 3 tài khoản mẫu và ticket mẫu cho môi trường local (Tuần 4)."

    def handle(self, *args, **options) -> None:
        roles = {
            Role.CUSTOMER: Role.objects.get_or_create(
                name=Role.CUSTOMER, defaults={"description": "Khách hàng / Nhân viên gửi yêu cầu"}
            )[0],
            Role.AGENT: Role.objects.get_or_create(
                name=Role.AGENT, defaults={"description": "Nhân viên hỗ trợ IT"}
            )[0],
            Role.MANAGER: Role.objects.get_or_create(
                name=Role.MANAGER, defaults={"description": "Quản lý bộ phận hỗ trợ"}
            )[0],
        }

        depts = {
            "it": Department.objects.get_or_create(
                name="IT Support", defaults={"description": "Bộ phận hỗ trợ kỹ thuật"}
            )[0],
            "sales": Department.objects.get_or_create(
                name="Kinh doanh", defaults={"description": "Phòng Kinh doanh"}
            )[0],
            "hr": Department.objects.get_or_create(
                name="Nhân sự", defaults={"description": "Phòng Nhân sự"}
            )[0],
        }

        categories = {
            "hw": Category.objects.get_or_create(
                name="Phần cứng", defaults={"description": "Máy tính, máy in, thiết bị ngoại vi"}
            )[0],
            "sw": Category.objects.get_or_create(
                name="Phần mềm", defaults={"description": "Cài đặt, cấp quyền ứng dụng nội bộ"}
            )[0],
            "net": Category.objects.get_or_create(
                name="Mạng", defaults={"description": "Wi-Fi, VPN, kết nối Internet"}
            )[0],
        }

        priorities = {
            1: Priority.objects.get_or_create(
                level=1, defaults={"name": "Thấp", "description": "Không gấp"}
            )[0],
            2: Priority.objects.get_or_create(
                level=2, defaults={"name": "Trung bình", "description": "Xử lý trong ngày"}
            )[0],
            3: Priority.objects.get_or_create(
                level=3, defaults={"name": "Cao", "description": "Khẩn cấp, SLA 24h"}
            )[0],
        }

        statuses = {
            Status.NEW: Status.objects.get_or_create(
                name=Status.NEW, defaults={"description": "Mới tạo"}
            )[0],
            Status.IN_PROGRESS: Status.objects.get_or_create(
                name=Status.IN_PROGRESS, defaults={"description": "Đang xử lý"}
            )[0],
            Status.RESOLVED: Status.objects.get_or_create(
                name=Status.RESOLVED, defaults={"description": "Đã xử lý"}
            )[0],
            Status.CLOSED: Status.objects.get_or_create(
                name=Status.CLOSED, defaults={"description": "Đã đóng"}
            )[0],
        }

        demo_users = [
            (
                "khach01",
                "Nguyễn Văn Khách",
                "khach01@ticketdesk.local",
                roles[Role.CUSTOMER],
                depts["sales"],
                False,
            ),
            (
                "khach02",
                "Trần Thị Minh",
                "khach02@ticketdesk.local",
                roles[Role.CUSTOMER],
                depts["hr"],
                False,
            ),
            (
                "nhanvien01",
                "Lê Hoàng An (IT)",
                "nhanvien01@ticketdesk.local",
                roles[Role.AGENT],
                depts["it"],
                True,
            ),
            (
                "quanly01",
                "Phạm Minh Quản Lý",
                "quanly01@ticketdesk.local",
                roles[Role.MANAGER],
                depts["it"],
                True,
            ),
        ]

        users: dict[str, User] = {}
        for username, full_name, email, role, dept, is_staff in demo_users:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "full_name": full_name,
                    "email": email,
                    "role": role,
                    "department": dept,
                    "is_staff": is_staff,
                    "is_superuser": username == "quanly01",
                },
            )
            if created:
                user.set_password("devpass123")
                user.save()
            users[username] = user

        if not Ticket.objects.exists():
            t1 = Ticket.objects.create(
                title="Máy in tầng 3 bị kẹt giấy liên tục",
                description="In báo cáo hợp đồng bị kẹt giấy ở khay 2, đèn báo đỏ.",
                created_by=users["khach01"],
                assignee=users["nhanvien01"],
                category=categories["hw"],
                priority=priorities[3],
                status=statuses[Status.IN_PROGRESS],
            )
            TicketHistory.objects.create(
                ticket=t1,
                changed_by=users["quanly01"],
                action="assigned",
                field_name="assignee",
                old_value="",
                new_value="nhanvien01",
            )
            Comment.objects.create(
                ticket=t1,
                user=users["nhanvien01"],
                content="Đã tiếp nhận, mình xuống tầng 3 kiểm tra ngay.",
            )
            Ticket.objects.create(
                title="Không kết nối được VPN công ty từ nhà",
                description="Báo lỗi timeout khi đăng nhập OpenVPN sáng nay.",
                created_by=users["khach01"],
                category=categories["net"],
                priority=priorities[2],
                status=statuses[Status.NEW],
            )
            Ticket.objects.create(
                title="Cấp quyền truy cập phần mềm chấm công",
                description="Nhân viên mới cần tài khoản truy cập hệ thống HR.",
                created_by=users["khach02"],
                category=categories["sw"],
                priority=priorities[1],
                status=statuses[Status.NEW],
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Đã seed thành công danh mục, 4 user mẫu (pass local: devpass123) và ticket mẫu."
            )
        )
