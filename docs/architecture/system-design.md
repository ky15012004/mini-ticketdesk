# Thiết Kế Tổng Thể Hệ Thống (`docs/architecture/system-design.md`)

> **Trạng thái:** Định hướng kiến trúc mục tiêu từ Giáo trình Rainscales v2.0 (sẽ được học viên chi tiết hóa và bảo vệ thiết kế chính thức ở **Tuần 3**).

## 1. Phong cách kiến trúc: Modular Monolith có tầng Service Layer

Hệ thống **Mini TicketDesk** áp dụng kiến trúc **Modular Monolith** chia theo domain nghiệp vụ, trong đó toàn bộ quy tắc nghiệp vụ cốt lõi đặt tại `services.py` để tái sử dụng thống nhất giữa giao diện Web (Django Template + HTMX), REST API (DRF) và tác vụ nền (Celery).

```mermaid
flowchart TD
    ClientWeb["Trình duyệt Web (Template + HTMX)"] --> Nginx["Nginx Reverse Proxy (HTTPS / Static / Media)"]
    ClientAPI["API Client / Mobile / Đối tác (JWT)"] --> Nginx
    Nginx --> Gunicorn["Gunicorn WSGI Server"]
    Gunicorn --> Views["Web Views (CBV) & DRF ViewSets"]
    Views --> Services["Service Layer (services.py)"]
    Services --> ORM["Django ORM / Models"]
    ORM --> PG[("PostgreSQL 16")]
    Services -->|"transaction.on_commit"| Redis[("Redis 7 (Broker & Cache)")]
    Services <-->|"Cache Stats"| Redis
    Redis --> Worker["Celery Worker (Email / Excel Export)"]
    Beat["Celery Beat (08:00 SLA Reminder)"] --> Redis
    Worker --> ORM
    Gunicorn -.->|"Exception Tracking"| Sentry["Sentry Monitoring"]
    Worker -.->|"Exception Tracking"| Sentry
```

## 2. Phân chia Module / Django Apps dự kiến (Tuần 3–4)
- `config/`: Quản lý settings đa môi trường (`base.py`, `dev.py`, `test.py`, `prod.py`), root URLconf, cấu hình WSGI và Celery.
- `apps/accounts/`: Custom `User` model, phân loại 3 vai trò (`customer`, `agent`, `manager`), xác thực người dùng.
- `apps/tickets/`: Nghiệp vụ trung tâm (`Category`, `Ticket`, `Comment`, `Attachment`, lịch sử thay đổi, `services.py`, `api/`, `tasks.py`).
- `apps/notifications/`: Quản lý gửi thông báo email và mẫu nội dung thông báo.
- `apps/core/` *(tùy chọn thiết kế ở Tuần 3)*: Base models (`TimeStampedModel`), healthcheck (`/healthz/`), tiện ích dùng chung.
