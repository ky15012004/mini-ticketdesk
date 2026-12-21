# Mini TicketDesk — Dự Án Thực Hành Full-Stack Python/Django (12 Tuần)

Hệ thống tiếp nhận và xử lý yêu cầu hỗ trợ nội bộ (**Mini TicketDesk**), được xây dựng xuyên suốt chương trình đào tạo **12 tuần Full-stack Python/Django** theo **Giáo trình Rainscales v2.0 (10/2026)**.

## 1. Kiến trúc & Công nghệ chủ đạo
- **Backend:** Python 3.12 · Django 5.2 LTS · Django REST Framework · SimpleJWT · `drf-spectacular` (OpenAPI/Swagger)
- **Database, Cache & Async:** PostgreSQL 16 · Redis 7 · Celery & Celery Beat · `openpyxl`
- **Frontend:** Django Template · HTMX · Bootstrap 5 (Responsive, không phụ thuộc SPA)
- **Quality & Tooling:** `uv` · `pytest` · `factory_boy` · `ruff` · `mypy` · `pre-commit`
- **DevOps & Production:** Docker (Multi-stage) · Docker Compose · Gunicorn · Nginx · Certbot HTTPS · GitHub Actions CI/CD · Sentry

## 2. Cấu trúc Repository
```text
TICKETDESK/
├── .ai/                 # Bộ nhớ context, quy tắc làm việc, trạng thái phiên & handoff cho AI Mentor
├── docs/                # Toàn bộ kế hoạch 12 tuần, tài liệu phân tích/thiết kế, ghi chú học tập & báo cáo tiến độ
│   ├── project/         # Tổng quan, yêu cầu, phạm vi MVP & Master Roadmap 12 tuần
│   ├── architecture/    # Thiết kế hệ thống, ERD/DB, đặc tả API & hồ sơ quyết định kỹ thuật (ADR)
│   ├── learning/        # Lộ trình chuyển đổi từ Java/Spring Boot sang Python/Django & sổ tay ghi chú
│   ├── progress/        # Current Status, Task Board, Daily Log, Backlog, Code Review & Báo cáo tuần
│   ├── setup/           # Kết quả khảo sát môi trường, hướng dẫn cài đặt Ngày 0 & sổ tay lệnh
│   ├── testing/         # Chiến lược kiểm thử (Kim tự tháp test) & danh mục Test Cases
│   └── deployment/      # Hướng dẫn triển khai VPS, Runbook vận hành & quy trình Backup/Restore
├── .github/             # Pull Request Template (8 mục Definition of Done) & GitHub Actions Workflows
├── src/                 # Mã nguồn ứng dụng Python/Django (triển khai từ Tuần 1 / Tuần 4)
├── tests/               # Kiểm thử tích hợp / kiểm thử cấp dự án
├── docker/              # Cấu hình đóng gói bổ trợ, Nginx & scripts vận hành
├── .env.example         # Mẫu biến môi trường (không chứa secret thật)
└── .gitignore           # Cấu hình loại trừ file tạm, .venv và .env
```

## 3. Điểm bắt đầu nhanh
- **Kế hoạch tổng thể 12 tuần:** Xem tại [`docs/project/roadmap.md`](docs/project/roadmap.md)
- **Bảng theo dõi công việc (Task Board):** Xem tại [`docs/progress/task-board.md`](docs/progress/task-board.md)
- **Lộ trình đối chiếu Spring Boot → Django:** Xem tại [`docs/learning/learning-roadmap.md`](docs/learning/learning-roadmap.md)
- **Trạng thái môi trường & Checklist Ngày 0:** Xem tại [`docs/setup/environment.md`](docs/setup/environment.md)
- **Context dành cho AI Mentor khi mở phiên mới:** Xem tại [`.ai/README.md`](.ai/README.md)
