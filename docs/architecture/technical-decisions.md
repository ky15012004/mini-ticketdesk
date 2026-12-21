# Hồ Sơ Quyết Định Kiến Trúc — ADR (`docs/architecture/technical-decisions.md`)

Mỗi quyết định kỹ thuật quan trọng được lưu lại ngắn gọn theo cấu trúc: **Bối cảnh → Quyết định → Hệ quả (+/-)**.

---

## ADR-000: Tổ chức mã nguồn ứng dụng trong thư mục `src/` tách biệt với `.ai/` và `docs/`
- **Ngày:** `2026-12-21`
- **Trạng thái:** Đã chấp nhận (Khởi tạo dự án)
- **Bối cảnh:** Giáo trình gốc đặt `config/` và `apps/` ở thư mục gốc cho ngắn gọn, nhưng dự án Mini TicketDesk duy trì thêm toàn bộ hệ thống tài liệu quản trị dự án (`docs/`) và bộ nhớ AI (`.ai/`). Nếu trộn lẫn thư mục Django ở root sẽ làm rối cấu trúc gốc.
- **Quyết định:** Đặt toàn bộ mã nguồn Python/Django (`manage.py`, `config/`, `apps/`, `templates/`, `static/`) gọn trong thư mục `src/`; cấu hình `pythonpath = ["src"]` trong `pyproject.toml` (cho `pytest`/`mypy`) và `WORKDIR /app/src` (hoặc `PYTHONPATH=/app/src`) trong `Dockerfile`.
- **Hệ quả:**
  - `+` Thư mục gốc sạch sẽ, phân tách rõ ràng giữa Hồ sơ quản trị (`.ai/`, `docs/`), Kiểm thử (`tests/`), Hạ tầng (`docker/`) và Mã nguồn (`src/`).
  - `-` Khi gõ lệnh `manage.py` từ thư mục gốc cần chỉ rõ `uv run python src/manage.py ...` (đã ghi sẵn trong `docs/setup/commands.md`).

---

## Khu vực dành cho các ADR tiếp theo (Từ Tuần 3)
- [ ] `ADR-001`: Lựa chọn PostgreSQL 16 chạy trên Docker làm CSDL chính (Tuần 3).
- [ ] `ADR-002`: Tách tầng Service Layer (`services.py`) dùng chung giữa Web View, DRF API và Celery Task (Tuần 3).
- [ ] `ADR-003`: Lựa chọn Django Template + HTMX thay vì SPA React/Vue cho giai đoạn MVP 12 tuần (Tuần 3 / Tuần 9).
