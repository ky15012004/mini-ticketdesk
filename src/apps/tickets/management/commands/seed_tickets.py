from __future__ import annotations

import random
from datetime import timedelta

from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.accounts.models import Role, User
from apps.tickets.models import Category, Priority, Status, Ticket


class Command(BaseCommand):
    help = "Seed dữ liệu lớn (mặc định 10.000 ticket) trên PostgreSQL để đo hiệu năng & tối ưu ORM."

    def add_arguments(self, parser) -> None:
        parser.add_argument("--count", type=int, default=10_000)

    def handle(self, *args, count: int, **options) -> None:
        if not Status.objects.exists() or not User.objects.exists():
            call_command("seed_initial_data")

        categories = list(Category.objects.all())
        priorities = list(Priority.objects.all())
        statuses = list(Status.objects.all())
        customers = list(User.objects.filter(role__name=Role.CUSTOMER)) or list(User.objects.all())
        agents = list(User.objects.filter(role__name__in=[Role.AGENT, Role.MANAGER]))

        subjects = [
            "Máy in tầng 3 báo kẹt giấy",
            "Không đăng nhập được VPN nội bộ",
            "Xin cấp quyền truy cập hệ thống ERP",
            "Laptop bị màn hình xanh khi mở Excel lớn",
            "Mạng Wi-Fi phòng họp B chập chờn",
            "Cài đặt môi trường Docker cho nhân sự mới",
            "Quên mật khẩu email công ty",
            "Màn hình phụ không nhận cổng HDMI",
        ]

        now = timezone.now()
        batch: list[Ticket] = []
        created_total = 0

        for idx in range(1, count + 1):
            st = random.choice(statuses)
            created_at = now - timedelta(hours=random.randint(1, 24 * 30))
            assignee = (
                None if st.name == Status.NEW and random.random() < 0.5 else random.choice(agents)
            )
            resolved_at = (
                created_at + timedelta(hours=random.randint(2, 48))
                if st.name in (Status.RESOLVED, Status.CLOSED)
                else None
            )
            closed_at = (
                (resolved_at or created_at) + timedelta(hours=2)
                if st.name == Status.CLOSED
                else None
            )

            batch.append(
                Ticket(
                    title=f"[Seed #{idx}] {random.choice(subjects)}",
                    description=f"Mô tả sự cố mẫu số {idx} kiểm thử hiệu năng PostgreSQL.",
                    created_by=random.choice(customers),
                    assignee=assignee,
                    category=random.choice(categories),
                    priority=random.choice(priorities),
                    status=st,
                    resolved_at=resolved_at,
                    closed_at=closed_at,
                )
            )

            if len(batch) >= 2000:
                Ticket.objects.bulk_create(batch, batch_size=2000)
                created_total += len(batch)
                batch.clear()

        if batch:
            Ticket.objects.bulk_create(batch, batch_size=2000)
            created_total += len(batch)

        total_now = Ticket.objects.count()
        self.stdout.write(
            self.style.SUCCESS(f"Đã seed thêm {created_total:,} ticket (Tổng: {total_now:,}).")
        )
