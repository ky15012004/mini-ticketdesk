# Chiến Lược Kiểm Thử — Mini TicketDesk (`docs/testing/test-strategy.md`)

Thiết kế theo **Kim tự tháp Test** của Giáo trình Rainscales v2.0 (chi tiết hóa và triển khai trọng tâm ở **Tuần 1 & Tuần 7**).

## 1. Ba tầng kiểm thử và công cụ
1. **Unit Test (Đáy kim tự tháp — Số lượng nhiều nhất, tốc độ nhanh nhất):**
   - Kiểm thử các hàm tính toán độc lập, validation, model properties/methods và các quy tắc trong `services.py`.
2. **Integration & API Test (Tầng giữa — Trọng tâm đảm bảo an toàn nghiệp vụ):**
   - Kiểm thử tương tác thực với PostgreSQL test DB (`pytest-django`), transaction/constraint, phân quyền `APIClient` (`401`, `403`, `404` chống IDOR, `409` xung đột trạng thái) và luồng Celery task (`CELERY_TASK_ALWAYS_EAGER` / mock hệ thống ngoài).
3. **UI / Smoke E2E Test (Đỉnh kim tự tháp):**
   - Kiểm tra các luồng giao diện chính trên trình duyệt (Template + HTMX) và endpoint `/healthz/` sau khi đóng gói/deploy.

## 2. Nguyên tắc viết test bắt buộc
- Áp dụng cấu trúc **AAA (Arrange – Act – Assert)**, mỗi hàm test kiểm chứng một hành vi rõ ràng.
- Dùng **`factory_boy` + `faker`** thay cho fixture JSON cứng.
- Tối ưu tốc độ chạy test trong `config/settings/test.py` (`MD5PasswordHasher`, `locmem.EmailBackend`, `--reuse-db`).
- Mọi kịch bản `Given / When / Then` viết ở **Tuần 2** đều phải được ánh xạ thành test tự động ở **Tuần 7**.
- **Chỉ tiêu chất lượng:** Độ phủ mã nguồn (**Coverage**) đạt **≥ 70%** cho phần nghiệp vụ (`apps/`), nhưng chất lượng assertion và trường hợp biên luôn ưu tiên hơn con số phần trăm đơn thuần.
