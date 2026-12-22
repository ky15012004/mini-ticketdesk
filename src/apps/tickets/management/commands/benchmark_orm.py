from __future__ import annotations

import time

from django.core.management.base import BaseCommand
from django.db import connection
from django.db.models import Count, Q
from django.test.utils import CaptureQueriesContext

from apps.accounts.models import Role, User
from apps.tickets.models import Status, Ticket


class Command(BaseCommand):
    help = "Đo thực tế số query, thời gian trước/sau tối ưu N+1 & EXPLAIN ANALYZE."

    def handle(self, *args, **options) -> None:
        total_tickets = Ticket.objects.count()
        self.stdout.write(f"=== BENCHMARK POSTGRESQL ({total_tickets:,} tickets) ===")

        # Case 1: 50 tickets list accessing 5 ForeignKeys
        with CaptureQueriesContext(connection) as q_naive_1:
            t0 = time.perf_counter()
            for t in Ticket.objects.all()[:50]:
                _ = (
                    t.category.name,
                    t.priority.name,
                    t.status.name,
                    t.created_by.username,
                    t.assignee.username if t.assignee else None,
                )
            ms_naive_1 = (time.perf_counter() - t0) * 1000

        with CaptureQueriesContext(connection) as q_opt_1:
            t0 = time.perf_counter()
            for t in Ticket.objects.select_related(
                "category", "priority", "status", "created_by", "assignee"
            )[:50]:
                _ = (
                    t.category.name,
                    t.priority.name,
                    t.status.name,
                    t.created_by.username,
                    t.assignee.username if t.assignee else None,
                )
            ms_opt_1 = (time.perf_counter() - t0) * 1000

        self.stdout.write(
            f"[N+1 #1 50 Ticket + 5 FK] Trước: {len(q_naive_1)} queries ({ms_naive_1:.2f} ms) "
            f"-> Sau select_related: {len(q_opt_1)} query ({ms_opt_1:.2f} ms)"
        )

        # Case 2: 30 tickets accessing reverse comments & comment authors
        with CaptureQueriesContext(connection) as q_naive_2:
            t0 = time.perf_counter()
            for t in Ticket.objects.all()[:30]:
                for c in t.comments.all():
                    _ = c.user.username
            ms_naive_2 = (time.perf_counter() - t0) * 1000

        with CaptureQueriesContext(connection) as q_opt_2:
            t0 = time.perf_counter()
            for t in Ticket.objects.prefetch_related("comments__user")[:30]:
                for c in t.comments.all():
                    _ = c.user.username
            ms_opt_2 = (time.perf_counter() - t0) * 1000

        self.stdout.write(
            f"[N+1 #2 30 Ticket + Comments] Trước: {len(q_naive_2)} queries ({ms_naive_2:.2f} ms) "
            f"-> Sau prefetch_related: {len(q_opt_2)} queries ({ms_opt_2:.2f} ms)"
        )

        # Case 3: Agent workload counts
        with CaptureQueriesContext(connection) as q_naive_3:
            t0 = time.perf_counter()
            agents = list(User.objects.filter(role__name__in=[Role.AGENT, Role.MANAGER]))
            for ag in agents:
                _ = ag.assigned_tickets.exclude(status__name=Status.CLOSED).count()
                _ = ag.assigned_tickets.filter(status__name=Status.RESOLVED).count()
            ms_naive_3 = (time.perf_counter() - t0) * 1000

        with CaptureQueriesContext(connection) as q_opt_3:
            t0 = time.perf_counter()
            _ = list(
                User.objects.filter(role__name__in=[Role.AGENT, Role.MANAGER]).annotate(
                    open_count=Count(
                        "assigned_tickets",
                        filter=~Q(assigned_tickets__status__name=Status.CLOSED),
                    ),
                    resolved_count=Count(
                        "assigned_tickets",
                        filter=Q(assigned_tickets__status__name=Status.RESOLVED),
                    ),
                )
            )
            ms_opt_3 = (time.perf_counter() - t0) * 1000

        self.stdout.write(
            f"[N+1 #3 Thống kê tải Agent] Trước: {len(q_naive_3)} queries ({ms_naive_3:.2f} ms) "
            f"-> Sau annotate(Count): {len(q_opt_3)} query ({ms_opt_3:.2f} ms)"
        )

        # EXPLAIN ANALYZE on PostgreSQL composite index idx_ticket_status_created
        st_new = Status.objects.filter(name=Status.NEW).first()
        if st_new and connection.vendor == "postgresql":
            self.stdout.write("\n=== EXPLAIN (ANALYZE, BUFFERS) idx_ticket_status_created ===")
            with connection.cursor() as cursor:
                cursor.execute("ANALYZE tickets_ticket;")
                cursor.execute(
                    """
                    EXPLAIN (ANALYZE, BUFFERS)
                    SELECT id, title, created_at
                    FROM tickets_ticket
                    WHERE status_id = %s
                    ORDER BY created_at DESC
                    LIMIT 20;
                    """,
                    [st_new.pk],
                )
                for (line,) in cursor.fetchall():
                    self.stdout.write(line)
