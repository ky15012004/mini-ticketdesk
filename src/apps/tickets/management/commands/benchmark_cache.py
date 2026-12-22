from __future__ import annotations

import time

from django.core.cache import cache
from django.core.management.base import BaseCommand

from apps.tickets.services import get_dashboard_stats


class Command(BaseCommand):
    help = "Đo thời gian phản hồi Dashboard trước và sau khi bật Redis Cache trên 10.000+ ticket."

    def handle(self, *args, **options) -> None:
        cache.clear()
        t0 = time.perf_counter()
        stats_miss = get_dashboard_stats(use_cache=True)
        ms_miss = (time.perf_counter() - t0) * 1000

        t1 = time.perf_counter()
        stats_hit = get_dashboard_stats(use_cache=True)
        ms_hit = (time.perf_counter() - t1) * 1000

        speedup = ms_miss / ms_hit if ms_hit > 0 else 0.0
        self.stdout.write(
            f"=== REDIS CACHE BENCHMARK ({stats_miss['summary']['total']:,} tickets) ===\n"
            f"Cache MISS (PostgreSQL ORM aggregate): {ms_miss:.2f} ms\n"
            f"Cache HIT  (Redis 7 in-memory):        {ms_hit:.2f} ms (nhanh gấp {speedup:.1f}x)"
        )
        assert stats_miss["summary"]["total"] == stats_hit["summary"]["total"]
