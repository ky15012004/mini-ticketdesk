# Runbook Vận Hành Hệ Thống (`docs/deployment/operations.md`)

> **Trạng thái:** Khung Runbook sẽ được điền đầy đủ thông số thực tế và nghiệm thu tại **Tuần 11 (`W11-T03`)**.

## Cấu trúc Runbook bắt buộc theo Giáo trình (Mục 5 — Tuần 11)
1. **Thông tin hệ thống:** Địa chỉ máy chủ, tên miền, sơ đồ cổng/dịch vụ, nơi lưu trữ biến môi trường (không ghi giá trị secret vào đây), người phụ trách.
2. **Quy trình Deploy & Rollback:** Lệnh phát hành bản mới và quy trình quay lui (rollback) về tag image ổn định liền trước khi `/healthz/` hoặc Sentry báo lỗi.
3. **Tra cứu Log & Giám sát:** Cách đọc log của `web`, `worker`, `beat`, Nginx; liên kết bảng điều khiển Sentry và Uptime Monitor.
4. **Kịch bản xử lý sự cố thường gặp:** Đầy ổ đĩa VPS, Redis mất kết nối, lỗi SMTP gửi email, migration thất bại.
5. **Liên kết quy trình Backup & Khôi phục:** Tham chiếu trực tiếp sang `docs/deployment/backup-recovery.md`.
