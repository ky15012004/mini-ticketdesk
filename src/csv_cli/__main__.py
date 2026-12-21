from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from .report import format_report, read_sales, summarize_sales


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="csv_cli",
        description="Đọc file CSV doanh thu, tổng hợp theo sản phẩm và xuất báo cáo.",
    )
    parser.add_argument("input_csv", type=Path, help="Đường dẫn tới file CSV đầu vào")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Đường dẫn file xuất báo cáo (bỏ trống để in ra terminal)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
    )
    args = build_parser().parse_args(argv)

    try:
        sales = read_sales(args.input_csv)
    except FileNotFoundError as exc:
        logging.getLogger(__name__).error("%s", exc)
        return 1

    report_text = format_report(summarize_sales(sales))
    if args.output is not None:
        args.output.write_text(report_text + "\n", encoding="utf-8")
        logging.getLogger(__name__).info("Đã xuất báo cáo tới: %s", args.output)
    else:
        print(report_text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
