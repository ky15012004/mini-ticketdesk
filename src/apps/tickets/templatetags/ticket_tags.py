from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

from django import template

register = template.Library()

STATUS_LABELS: dict[str, str] = {
    "new": "Mới",
    "in_progress": "Đang xử lý",
    "resolved": "Đã xử lý",
    "closed": "Đã đóng",
}


@register.filter
def status_label(status_name: str) -> str:
    """Chuyển mã trạng thái kỹ thuật sang nhãn tiếng Việt dễ đọc."""
    key = str(status_name or "")
    return STATUS_LABELS.get(key, key)


@register.filter
def priority_badge_class(level: int | None) -> str:
    """Ánh xạ cấp độ ưu tiên (level) sang CSS class của badge."""
    lvl = int(level or 1)
    if lvl >= 3:
        return "prio-high"
    if lvl == 2:
        return "prio-medium"
    return "prio-low"


@register.simple_tag(takes_context=True)
def querystring_page(context: dict[str, Any], page_number: int) -> str:
    """Sinh query string phân trang giữ nguyên các tham số tìm kiếm/lọc hiện tại."""
    request = context.get("request")
    if request is None:
        return f"?page={page_number}"
    allowed_keys = ("q", "status", "priority", "category")
    params: dict[str, str] = {}
    for key in allowed_keys:
        val = request.GET.get(key, "")
        if val:
            params[key] = val
    params["page"] = str(page_number)
    return f"?{urlencode(params)}"
