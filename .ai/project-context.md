# Project Context — Mini TicketDesk

## 1. Mục tiêu dự án & đào tạo
- **Tên dự án thực hành:** **Mini TicketDesk** — Hệ thống tiếp nhận và xử lý yêu cầu hỗ trợ nội bộ.
- **Mục tiêu kép:**
  1. Hoàn thành trọn vẹn chương trình **12 tuần Full-stack Python/Django** từ khâu phân tích yêu cầu, thiết kế hệ thống, phát triển backend/API, kiểm thử, xử lý tác vụ nền, dựng giao diện HTMX đến đóng gói Docker, thiết lập CI/CD và triển khai vận hành trên VPS Production.
  2. Chuyển đổi tư duy vững chắc từ nền tảng **Java / Spring Boot** sang tư duy chuẩn mực (**Pythonic / Django idiomatic**) của một Senior Python Backend Engineer.

## 2. Nguồn giáo trình chuẩn (Highest Priority)
- **Tên tài liệu:** Rainscales – Giáo trình Full-stack Python/Django – `v2.0 – 10/2026`.
- **URL gốc:** https://docs.google.com/document/d/1r-ToEhx-gu_r6Ivu-vRAUPw0HlWeSbRhz2mXIsRGXbk/edit?tab=t.0
- **Thứ tự ưu tiên kiến thức:**
  1. Giáo trình Rainscales v2.0 (10/2026).
  2. Yêu cầu bổ sung trực tiếp của học viên.
  3. Tài liệu chính thức (Official Docs) của Python, Django, DRF, PostgreSQL, Celery, Redis, pytest, uv, Docker, HTMX.
  4. Kinh nghiệm thực chiến của Senior Technical Mentor (mọi phần mở rộng ngoài giáo trình phải gắn nhãn rõ ràng, nêu lý do và không làm lệch tiến độ).

## 3. Hồ sơ năng lực hiện tại của học viên
- **Trình độ nền tảng:** Tốt nghiệp CNTT, đã có kinh nghiệm phát triển dự án Backend thực tế.
- **Công nghệ đã làm việc:** Java, Spring Boot, REST API, OOP, PostgreSQL, SQL, Docker, Git/GitHub, Kafka & xử lý bất đồng bộ, Linux, Nginx, triển khai VPS, các khái niệm hệ thống phân tán.
- **Chiến lược hướng dẫn:** Không dạy lại kiến thức lập trình vỡ lòng; giải thích bản chất thông qua đối chiếu tương đồng và khác biệt giữa hệ sinh thái **Java/Spring Boot** và **Python/Django** (nhưng tuyệt đối không ép Django viết theo kiểu Java boilerplate).

## 4. Stack công nghệ bắt buộc
- **Ngôn ngữ & Package Manager:** Python 3.12, `uv`.
- **Backend & Web:** Django (dòng 5.2 LTS tương thích cú pháp 5.1+ trong giáo trình), `django-environ`.
- **REST API:** Django REST Framework (DRF), `djangorestframework-simplejwt`, `django-filter`, `drf-spectacular` (OpenAPI/Swagger).
- **Database & Cache & Queue:** PostgreSQL 16 (`psycopg[binary]`), Redis 7, Celery, Celery Beat, `openpyxl`.
- **Frontend:** Django Template, HTMX, HTML5/CSS3/JS ES6+, Bootstrap 5 (không đưa React/Vue vào phạm vi bắt buộc).
- **Testing & Code Quality:** `pytest`, `pytest-django`, `pytest-cov`, `factory-boy`, `faker`, `ruff`, `mypy`, `pre-commit`, `django-debug-toolbar`.
- **DevOps & Monitoring:** Docker, Docker Compose, Gunicorn, Nginx, Certbot (Let's Encrypt), GitHub Actions, GHCR, Sentry, Mailpit (local SMTP test).

## 5. Kiến trúc mục tiêu & cấu trúc thư mục
- **Kiến trúc:** Modular Monolith chia theo domain nghiệp vụ (`accounts`, `tickets`, `notifications`, `core`), tách rõ **Service Layer (`services.py`)** để Web View (CBV/HTMX), DRF API (`ViewSet`) và Celery Task dùng chung logic nghiệp vụ.
- **Tổ chức repository tại `c:\Users\lengo\OneDrive\Documents\TICKETDESK`:**
  - `.ai/`: Bộ nhớ context, quy tắc làm việc, trạng thái phiên và bàn giao cho AI.
  - `docs/`: Toàn bộ hồ sơ dự án, kiến trúc, ADR, ghi chú học tập, cài đặt, kiểm thử, vận hành và theo dõi tiến độ/báo cáo tuần.
  - `.github/`: PR template (8 mục Definition of Done) và GitHub Actions workflows.
  - `src/`: Mã nguồn ứng dụng Python/Django (`config/`, `apps/`, `templates/`, `static/`, `manage.py`).
  - `tests/`: Kiểm thử tích hợp / kiểm thử cấp dự án (cùng các test theo từng app).
  - `docker/`: Cấu hình phụ trợ đóng gói, Nginx, scripts vận hành.

## 6. Các quyết định kỹ thuật & lưu ý ban đầu
1. **Custom User Model ngay từ đầu (`accounts.User`):** Bắt buộc khởi tạo trước lần `migrate` đầu tiên ở Tuần 4 (gồm 3 vai trò: `customer`, `agent`, `manager`).
2. **Quản lý cấu hình 12-Factor:** Tách `config/settings/{base,dev,test,prod}.py`, đọc biến môi trường qua `django-environ`, chỉ commit `.env.example`.
3. **Kiểm soát phân quyền đa tầng:** Lọc dữ liệu ngay trong `get_queryset()` kết hợp Object-level Permission và kiểm thử chống IDOR.
4. **Cập nhật minh bạch so với ví dụ giáo trình:**
   - Dùng dòng **Django 5.2 LTS** trên **Python 3.12** (tương thích hoàn toàn với `CheckConstraint(condition=...)` trong giáo trình Tuần 5).
   - Dùng hook `ruff-check` + `ruff-format` với phiên bản `ruff-pre-commit` ổn định mới nhất (thay cho `rev: v0.6.9` / `id: ruff` cũ).
   - Dùng phiên bản `astral-sh/setup-uv` ổn định mới nhất khi thiết lập GitHub Actions ở Tuần 10.
5. **Lưu ý môi trường Windows & OneDrive:** Workspace hiện nằm trong `OneDrive\Documents\TICKETDESK`. Cần cấu hình tách thư mục `.venv` ra ngoài OneDrive (qua `UV_PROJECT_ENVIRONMENT`) hoặc làm việc trên WSL2 theo hướng dẫn Ngày 0 để tránh xung đột đồng bộ file và chậm I/O.

## 7. Trạng thái hoàn thành hiện tại
- **Đã hoàn thành (`DONE`):**
  - Giai đoạn 1 → 4: Đọc toàn văn giáo trình Rainscales v2.0, kiểm tra AI Skills và khởi tạo hệ thống tài liệu kế hoạch Markdown.
  - Giai đoạn 2 & 5 (**Ngày 0 — 100% `DONE`**): Hoàn thành đủ 6/6 hạng mục Checklist Ngày 0 (`Python 3.12.12`, `uv 0.10.7`, SSH GitHub `ky15012004`, Docker `postgres:16` + `redis:7`, VS Code 7 extensions + Ruff, DBeaver `localhost:5432`, chốt dùng Postman, chạy thử Django `5.2.20` + `pytest 9.2.0`).
- **Đang thực hiện (`IN_PROGRESS`):**
  - **Tuần 01 — Công cụ và nền tảng làm việc**: Đã lập kế hoạch chi tiết tại `docs/progress/week-01-plan.md`, đang triển khai buổi học đầu tiên (`W01-T01` & `W01-T02`).
