import logging
from pathlib import Path

import pytest

from csv_cli.report import Sale, format_report, read_sales, summarize_sales


def test_sale_total() -> None:
    sale = Sale(product="Bút", quantity=2, price=10.0)
    assert sale.total == 20.0


def test_read_sales_skips_invalid_rows_and_logs_warning(
    tmp_path: Path,
    caplog: pytest.LogCaptureFixture,
) -> None:
    csv_file = tmp_path / "sales.csv"
    csv_file.write_text(
        "product,quantity,price\nBút,2,10\nVở,abc,5\nThước,-1,7\n",
        encoding="utf-8",
    )

    with caplog.at_level(logging.WARNING):
        sales = read_sales(csv_file)

    assert sales == [Sale(product="Bút", quantity=2, price=10.0)]
    assert len(caplog.records) == 2


def test_read_sales_raises_for_missing_file(tmp_path: Path) -> None:
    missing = tmp_path / "does_not_exist.csv"
    with pytest.raises(FileNotFoundError):
        read_sales(missing)


def test_summarize_sales_aggregates_and_sorts_descending() -> None:
    sales = [
        Sale(product="Chuột", quantity=1, price=300.0),
        Sale(product="Bàn phím", quantity=2, price=500.0),
        Sale(product="Chuột", quantity=2, price=300.0),
    ]

    summary = summarize_sales(sales)

    assert list(summary.items()) == [
        ("Bàn phím", 1000.0),
        ("Chuột", 900.0),
    ]


def test_format_report_contains_products_and_grand_total() -> None:
    report = format_report({"Bàn phím": 1000.0, "Chuột": 900.0})

    assert "Bàn phím" in report
    assert "Chuột" in report
    assert "1,900.00" in report
