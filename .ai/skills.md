# Báo Cáo Kiểm Tra & Quản Lý AI Skills (`.ai/skills.md`)

Cập nhật lần cuối: `2026-12-21`
Nền tảng hiện tại: **Google Antigravity**

## 1. Quy trình đã thực hiện
1. Kiểm tra danh sách Built-in Skills và Installed Plugins hiện có trên hệ thống Antigravity.
2. Cài đặt và kiểm chứng thực tế plugin chính thức **Google Docs (`antigravity-plugins-official/plugin/gdocs`)** để đọc trực tiếp toàn văn Giáo trình Rainscales v2.0.
3. Truy vấn danh mục **Agent Marketplace** cho toàn bộ 14 nhóm kỹ năng yêu cầu (Python, Django, DRF, PostgreSQL, Architecture, Git/GitHub, Testing, Debugging, Docker/DevOps, Linux/Deployment, Celery/Redis, Security, Documentation, Code Review).
4. Tuân thủ nguyên tắc an toàn tối thiểu (Least Privilege): Không cài đặt các plugin SaaS bên thứ ba không cần thiết (như Supabase, Aiven, SonarQube Cloud, CodeRabbit, Auth0) để tránh mở quyền truy cập ngoài phạm vi giáo trình.

## 2. Bảng trạng thái 14 nhóm Skills

*Các trạng thái hợp lệ: `Đã có sẵn` | `Đã cài đặt` | `Đã kiểm tra` | `Chưa có` | `Không hỗ trợ` | `Không cần thiết`.*

| Skill | Trạng thái | Mục đích | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Python Development** | Đã có sẵn | Viết và review Python | Nền tảng hỗ trợ trực tiếp đọc/sửa code và chạy CLI `uv`, `python`, `ruff` trong sandbox. Marketplace không có plugin Python Web riêng cần cài thêm. |
| **Django Development** | Chưa có | Django Core, ORM, Views, Middleware | Đã tra cứu Marketplace: chưa có skill/plugin chuyên biệt cho Django. Sử dụng trực tiếp năng lực core agent + Django CLI + tài liệu chính thức Django 5.2. |
| **DRF** | Chưa có | REST API, Serializer, ViewSet, Permission | Đã tra cứu Marketplace: chưa có skill/plugin riêng cho DRF. Triển khai và kiểm chứng trực tiếp qua DRF, `drf-spectacular` và `pytest`. |
| **PostgreSQL** | Đã kiểm tra | SQL, thiết kế DB, Index, tối ưu truy vấn | Marketplace chỉ có plugin cloud DB (Supabase, Aiven) — *Không cần thiết* vì giáo trình dùng PostgreSQL 16 chạy local bằng Docker. Tương tác trực tiếp qua Docker `psql` và Django ORM. |
| **Software Architecture** | Đã có sẵn | Phân tích và thiết kế hệ thống | Hỗ trợ trực tiếp vẽ sơ đồ Mermaid (ERD, Sequence, Architecture), viết ADR và skill có sẵn `generative_ui` khi cần trực quan hóa. |
| **Git & GitHub** | Đã có sẵn | Branch, Commit, PR, Review | Thực thi trực tiếp Git CLI (`git`) trên máy theo đúng quy trình `main ← develop ← feature/*` và Conventional Commits. |
| **Testing & QA** | Đã có sẵn | pytest, Integration Test, API Test | Thực thi trực tiếp `pytest`, `pytest-django`, `pytest-cov` qua terminal và có sẵn subagent `browser` khi cần kiểm tra giao diện web thực tế. |
| **Debugging** | Đã có sẵn | Phân tích lỗi, log và stack trace | Hỗ trợ đọc log, phân tích traceback, kiểm tra truy vấn và chẩn đoán trực tiếp trong workspace. |
| **Docker & DevOps** | Đã có sẵn | Dockerfile, Compose, CI/CD | Soạn thảo cấu hình Multi-stage `Dockerfile`, `docker-compose.yml`, GitHub Actions workflow và chạy `docker` CLI trực tiếp. |
| **Linux & Deployment** | Đã có sẵn | VPS, Nginx, Gunicorn, HTTPS | Hỗ trợ biên soạn cấu hình Nginx, systemd/Docker, `ufw`, Certbot, script deploy/backup và Runbook vận hành. |
| **Celery & Redis** | Chưa có | Background Task, Worker, Queue | Đã tra cứu Marketplace: chưa có plugin riêng cho Celery/Redis. Thao tác trực tiếp qua `celery` CLI và container `redis:7`. |
| **Security** | Đã kiểm tra | Authentication, Authorization, OWASP | Marketplace có plugin SAST doanh nghiệp (SonarQube, Cortex AppSec, Endor Labs) yêu cầu tài khoản ngoài — *Không cần thiết* cài đặt. Kiểm soát trực tiếp qua `manage.py check --deploy`, review OWASP Top 10 và test chống IDOR/CSRF. |
| **Documentation** | Đã cài đặt | Tài liệu Markdown, ADR, README | Đã cài đặt & kiểm chứng plugin **Google Docs (`gdocs`)** để kết nối tài liệu nguồn; quản lý toàn bộ `.ai/` và `docs/` trực tiếp bằng công cụ file có sẵn. |
| **Code Review** | Đã có sẵn | Review chất lượng và maintainability | Thực hiện review trực tiếp trên mã nguồn và `git diff` theo checklist Senior Developer & 8 tiêu chí Definition of Done (không cần cài plugin ngoài như CodeRabbit/Qodo). |
