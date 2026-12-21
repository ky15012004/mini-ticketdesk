from __future__ import annotations

import csv
import logging
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Sale:
    """Đại diện một dòng giao dịch hợp lệ (tương đương Java `record`)."""

    product: str
    quantity: int
    price: float

    @property
    def total(self) -> float:
        return self.quantity * self.price


def read_sales(path: Path) -> list[Sale]:
    """Đọc file CSV, bỏ qua dòng sai định dạng và ghi log cảnh báo cụ thể."""
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy file CSV: {path}")

    sales: list[Sale] = []
    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for line_no, row in enumerate(reader, start=2):
            try:
                product = (row["product"] or "").strip()
                quantity = int(row["quantity"])
                price = float(row["price"])
                if not product or quantity <= 0 or price < 0:
                    raise ValueError("Tên sản phẩm rỗng hoặc số lượng/đơn giá không hợp lệ")
                sales.append(Sale(product=product, quantity=quantity, price=price))
            except (KeyError, ValueError, TypeError) as exc:
                logger.warning("Bỏ qua dòng %d lỗi (%s): %s", line_no, exc, row)

    return sales


def summarize_sales(sales: list[Sale]) -> dict[str, float]:
    """Tổng hợp doanh thu theo từng sản phẩm, sắp xếp giảm dần theo doanh thu."""
    totals: dict[str, float] = defaultdict(float)
    for sale in sales:
        totals[sale.product] += sale.total
    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


def format_report(summary: dict[str, float]) -> str:
    """Định dạng bảng báo cáo văn bản dễ đọc để in ra terminal hoặc xuất file."""
    if not summary:
        return "Không có dữ liệu hợp lệ để lập báo cáo."

    lines = [
        "BÁO CÁO TỔNG HỢP DOANH THU",
        "-" * 42,
        f"{'Sản phẩm':<24} {'Doanh thu':>16}",
        "-" * 42,
    ]
    grand_total = 0.0
    for product, revenue in summary.items():
        grand_total += revenue
        lines.append(f"{product:<24} {revenue:>16,.2f}")
    lines.append("-" * 42)
    lines.append(f"{'TỔNG CỘNG':<24} {grand_total:>16,.2f}")
    return "\n".join(lines)
