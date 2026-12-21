# Phạm Vi Dự Án & Phân Loại Ưu Tiên (`docs/project/scope.md`)

> **Trạng thái:** Khung phạm vi chuẩn theo Giáo trình Rainscales v2.0 (sẽ được học viên chốt lại bảng MoSCoW chi tiết ở cuối **Tuần 2**).

## 1. Trong phạm vi 12 tuần (In-Scope)

### Must Have (Bắt buộc cho MVP)
- Quản lý người dùng Custom `User` với 3 vai trò (`customer`, `agent`, `manager`).
- Quản lý danh mục (`Category`) và toàn bộ vòng đời `Ticket` (tạo, xem, lọc, tìm kiếm, phân công, đổi trạng thái, đóng ticket).
- Bình luận trao đổi trên ticket (`Comment`).
- Phân quyền chặt chẽ ở cả giao diện Web và REST API (chống IDOR).
- REST API hoàn chỉnh với DRF, xác thực JWT, phân trang/lọc/tìm kiếm/sắp xếp và tài liệu Swagger UI.
- Gửi email thông báo bất đồng bộ qua Celery + Redis.
- Giao diện Web 5 màn hình chính bằng Django Template + Bootstrap + HTMX (responsive cơ bản).
- Bộ test tự động `pytest` đạt coverage ≥ 70% phần nghiệp vụ.
- Đóng gói Docker & Docker Compose, GitHub Actions CI, triển khai VPS có HTTPS, Sentry, backup/restore PostgreSQL và Runbook.

### Should Have (Nên hoàn thành trong lộ trình chuẩn)
- Đính kèm file an toàn (`Attachment`, giới hạn 5 MB, kiểm tra phần mở rộng).
- Trang Dashboard thống kê theo trạng thái, nhân viên xử lý, SLA kèm Redis Cache.
- Xuất báo cáo Excel chạy nền bằng `openpyxl` + Celery.
- Tác vụ định kỳ Celery Beat nhắc ticket quá hạn mỗi sáng.
- Lưu lịch sử thay đổi trạng thái/người xử lý của ticket.

### Could Have (Điểm cộng nếu còn thời gian sau khi đạt chuẩn chính)
- Full-text search tiếng Việt nâng cao trên PostgreSQL (`SearchVector`).
- Lưu trữ file đính kèm qua S3-compatible storage (`django-storages`).
- Rate limiting (DRF Throttling) cho các endpoint nhạy cảm.

## 2. Ngoài phạm vi MVP (Out-of-Scope / Won't Have trong 12 tuần)
- **Không xây dựng SPA bằng React / Vue / Angular / Next.js** (hướng mở rộng sau khóa học).
- **Không chia tách Microservices** hoặc dùng Kafka/RabbitMQ phức tạp (giữ kiến trúc Modular Monolith + Celery/Redis).
- **Không làm:** Chat thời gian thực qua WebSocket, ứng dụng di động native, tích hợp tổng đài thoại (VoIP) hoặc đăng nhập mạng xã hội OAuth2 (trừ khi đã xong toàn bộ mục chính).
