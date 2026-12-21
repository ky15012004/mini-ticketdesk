# Task Board — Mini TicketDesk (`docs/progress/task-board.md`)

> **Quy ước trạng thái:** `TODO` | `IN_PROGRESS` | `REVIEW` | `DONE` | `BLOCKED` | `DEFERRED`
> **Nguyên tắc:** Chỉ chuyển sang `DONE` khi học viên đã thực thi và có kết quả kiểm chứng thực tế.

---

## 1. Giai đoạn Khởi tạo & Ngày 0 — Chuẩn bị môi trường (`HOÀN THÀNH 100%`)

| ID | Task | Tuần | Trạng thái | Thời gian | Kết quả / Tiêu chí hoàn thành |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `PREP-01` | Đọc và phân tích toàn văn Giáo trình Rainscales v2.0 | Prep | `DONE` | 1h | Đã đọc toàn văn 9 mục + 3 phụ lục + 11 sơ đồ từ Google Docs chính thức |
| `PREP-02` | Kiểm tra & chuẩn bị AI Skills trên nền tảng | Prep | `DONE` | 0.5h | Đã cài `gdocs`, rà soát 14 nhóm kỹ năng và lập báo cáo `.ai/skills.md` |
| `PREP-03` | Khởi tạo cấu trúc tài liệu Context & Kế hoạch 12 tuần | Prep | `DONE` | 1h | Đã tạo đầy đủ `.ai/`, `docs/`, `.github/pull_request_template.md`, `.gitignore`, `.env.example` |
| `D00-T01` | Khảo sát máy thực tế & chốt chế độ phát triển (Windows Native + Docker Desktop) | Ngày 0 | `DONE` | 0.5h | Đã xác nhận Windows 11 x64, `uv 0.10.7`, `git 2.49.0`, `Docker 29.1.3`, `VS Code 1.150.0`, `DBeaver` |
| `D00-T02` | Cài đặt và xác nhận Python 3.12 qua `uv` | Ngày 0 | `DONE` | 0.5h | Đã cài `cpython-3.12.12-windows-x86_64-none` thành công (giữ nguyên Python 3.14/3.15 sẵn có) |
| `D00-T03` | Kiểm tra cấu hình Git & kết nối SSH với GitHub | Ngày 0 | `DONE` | 0.5h | Đã đặt `init.defaultBranch = main`; `ssh -T git@github.com` xác thực thành công (`ky15012004`) |
| `D00-T04` | Khởi chạy PostgreSQL 16 & Redis 7 trên Docker Desktop | Ngày 0 | `DONE` | 0.5h | `pg` (`postgres:16`, cổng `5432`) & `redis` (`redis:7`, cổng `6379`) đang `Up`, đã test `pg_isready` và `PONG` |
| `D00-T05` | Cấu hình VS Code + Ruff, DBeaver và Bruno/Postman | Ngày 0 | `DONE` | 0.5h | Đủ 7 VS Code extensions + `.vscode/settings.json`; DBeaver đã kết nối `localhost:5432`; chốt dùng Postman |
| `D00-T06` | Kiểm thử chạy Django mẫu & `pytest` cơ bản | Ngày 0 | `DONE` | 0.5h | Đã chạy xanh `django 5.2.20` (`200 OK`), `ruff 0.17.8` và `pytest 9.2.0` (`1 passed`) trên Python `3.12.12` |

---

## 2. Kế hoạch chi tiết Tuần 01 — Công cụ và nền tảng làm việc (`ĐANG THỰC HIỆN`)

> Đặc tả đầy đủ 10 thuộc tính của từng task xem tại [`docs/progress/week-01-plan.md`](week-01-plan.md).

| ID | Task | Ngày dự kiến | Trạng thái | Thời gian | Đầu ra & Tiêu chí hoàn thành |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `W01-T01` | Onboarding quy trình Sprint, cấu hình `.venv` ngoài OneDrive & 20 lệnh Linux Terminal | Thứ 2 | `DONE` | 2h | Đã đặt `UV_PROJECT_ENVIRONMENT = %USERPROFILE%\.venvs\ticketdesk`, dọn thư mục thừa và ghi chú `chmod 600` |
| `W01-T02` | Thiết lập Git Repository, nhánh `main`/`develop` & luyện Rebase/Conflict | Thứ 3 | `IN_PROGRESS` | 2.5h | Đã `git init`, tạo `main` & `develop`, cấu hình `origin` và diễn tập `rebase` conflict sạch lịch sử; chờ tạo repo trống `mini-ticketdesk` trên GitHub để push |
| `W01-T03` | Xây dựng CLI Python đọc & tổng hợp báo cáo từ CSV | Thứ 4 | `DONE` | 3h | Hoàn thiện `src/csv_cli/` (Type Hints, `@dataclass`, `pathlib`, `logging`, `argparse`), chạy chuẩn trên `sample_sales.csv` |
| `W01-T04` | Viết Unit Test bằng `pytest` & cấu hình `ruff` + `pre-commit` | Thứ 5 | `DONE` | 2.5h | `5 passed in 0.17s` (`tests/test_csv_cli.py`), `ruff check` & `ruff format` sạch 100%, đã cài và kích hoạt `.git/hooks/pre-commit` |
| `W01-T05` | Mở Pull Request đầu tiên, Code Review & Merge vào `develop` | Thứ 6 | `IN_PROGRESS` | 1.5h | Nhánh `feature/TD-01-csv-report-cli` đã sẵn sàng; chờ tạo repo trống `mini-ticketdesk` trên GitHub để push & mở PR #1 |
| `W01-T06` | Kiểm tra 6 câu hỏi cuối Tuần 1, Retro & Xuất báo cáo `week-01.md` | Thứ 6 | `TODO` | 1.5h | Trả lời đạt 6 câu hỏi kiểm tra Tuần 1 trong giáo trình; lưu báo cáo `docs/progress/weekly-reports/week-01.md` |

---

## 3. Lộ trình Task các tuần tiếp theo (Tuần 02 → Tuần 12)

> Đầu mỗi tuần, các hạng mục dưới đây sẽ được rã chi tiết đến từng file/module và lịch Thứ Hai → Thứ Sáu theo đúng Mục VIII.

| ID | Task trọng tâm theo giáo trình | Tuần | Trạng thái | Thời gian | Sản phẩm đầu ra cần kiểm chứng |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `W02-T01` | Xác định Stakeholder, Actor & Phỏng vấn khách hàng giả lập | T2 | `TODO` | 3h | Danh sách stakeholder + Biên bản phỏng vấn TicketDesk |
| `W02-T02` | Viết 10–15 User Stories (INVEST) & Acceptance Criteria (`Given/When/Then`) | T2 | `TODO` | 4h | Đầy đủ kịch bản thành công và kịch bản lỗi trong `docs/project/requirements.md` |
| `W02-T03` | Đặc tả NFR định lượng, xếp ưu tiên MoSCoW & chốt MVP v1 | T2 | `TODO` | 2h | Cập nhật `docs/project/scope.md` được duyệt |
| `W02-T04` | Trả lời 6 câu hỏi Tuần 2 & Xuất báo cáo `week-02.md` | T2 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-02.md` |
| `W03-T01` | Thiết kế mô hình dữ liệu chuẩn hóa 1NF–3NF & vẽ ERD v1 | T3 | `TODO` | 3h | Sơ đồ ERD hoàn chỉnh trong `docs/architecture/database-design.md` |
| `W03-T02` | Đặc tả ≥ 10 REST API endpoints, status codes & cấu trúc lỗi thống nhất | T3 | `TODO` | 3h | Bảng đặc tả/OpenAPI trong `docs/architecture/api-design.md` |
| `W03-T03` | Thiết kế kiến trúc Django (`apps/`, `services.py`), viết ADR & Wireframe 5 màn hình | T3 | `TODO` | 3.5h | `system-design.md`, `technical-decisions.md` + 5 Wireframes được Mentor duyệt |
| `W03-T04` | Trả lời 6 câu hỏi Tuần 3 & Xuất báo cáo `week-03.md` | T3 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-03.md` |
| `W04-T01` | Dựng khung dự án Django trong `src/`, tách `settings/{base,dev,test,prod}.py` & Custom `User` | T4 | `TODO` | 3h | `accounts.User` (3 vai trò) chạy migration đầu tiên thành công |
| `W04-T02` | Hiện thực Model `Category`, `Ticket`, `Comment` & cấu hình Django Admin | T4 | `TODO` | 3h | Quản lý được dữ liệu qua Django Admin với filter/search |
| `W04-T03` | Xây dựng CRUD Ticket (CBV + ModelForm), Auth Login/Logout & lọc `get_queryset` | T4 | `TODO` | 4h | Web CRUD chạy local với dữ liệu mẫu, phân quyền đúng vai trò |
| `W04-T04` | Trả lời 6 câu hỏi Tuần 4 & Xuất báo cáo `week-04.md` | T4 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-04.md` |
| `W05-T01` | Chuyển CSDL sang PostgreSQL 16 & xây dựng truy vấn thống kê (`Q`, `F`, `annotate`) | T5 | `TODO` | 3.5h | Trang thống kê theo trạng thái và nhân viên xử lý chạy trên PostgreSQL |
| `W05-T02` | Viết lệnh `seed_tickets` (10.000 dòng), sửa ≥ 3 lỗi N+1, đánh Index & đo `EXPLAIN` | T5 | `TODO` | 4h | Bảng đo số lượng query & thời gian phản hồi trước / sau tối ưu |
| `W05-T03` | Hiện thực `services.assign_ticket` với `transaction.atomic` & `select_for_update` | T5 | `TODO` | 2.5h | Xử lý an toàn đồng thời và chặn gán ticket đã đóng |
| `W05-T04` | Trả lời 6 câu hỏi Tuần 5 & Xuất báo cáo `week-05.md` | T5 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-05.md` |
| `W06-T01` | Xây dựng Serializer, ViewSet, Router, Pagination, Filter, Search & Ordering | T6 | `TODO` | 3.5h | CRUD API cho toàn bộ thực thể Mini TicketDesk |
| `W06-T02` | Tích hợp JWT (`simplejwt`), Custom Permissions & Custom Actions (`assign`, `close`) | T6 | `TODO` | 3.5h | Phân quyền API chặt chẽ, trả đúng `401/403/404/409` |
| `W06-T03` | Tích hợp `drf-spectacular` Swagger UI, tạo bộ Bruno/Postman & kiểm thử chống IDOR | T6 | `TODO` | 3h | `/api/docs/` hoạt động, collection test khớp đặc tả Tuần 3 |
| `W06-T04` | Trả lời 6 câu hỏi Tuần 6 & Xuất báo cáo `week-06.md` | T6 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-06.md` |
| `W07-T01` | Cấu hình `pytest-django`, `settings/test.py` & bộ Factory (`factory_boy`, `faker`) | T7 | `TODO` | 2.5h | Chạy test nhanh, độc lập với Factory chuẩn |
| `W07-T02` | Viết Unit & Integration Test cho Model, Service Layer và REST API (từ AC Tuần 2) | T7 | `TODO` | 5h | Đủ test phân quyền, IDOR, lỗi nghiệp vụ; coverage nghiệp vụ ≥ 70% |
| `W07-T03` | Kiểm tra chất lượng code với `ruff`, `mypy` & thực hiện Code Review sâu | T7 | `TODO` | 2.5h | Toàn bộ test và linter xanh |
| `W07-T04` | Trả lời 6 câu hỏi Tuần 7 & Xuất báo cáo `week-07.md` | T7 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-07.md` |
| `W08-T01` | Cấu hình Celery + Redis & Task gửi email thông báo (`on_commit`, retry, Mailpit) | T8 | `TODO` | 3.5h | Worker gửi email thành công vào Mailpit khi ticket đổi trạng thái |
| `W08-T02` | Xuất báo cáo Excel chạy nền (`openpyxl`) & Celery Beat nhắc ticket quá hạn | T8 | `TODO` | 3.5h | Tải được file Excel xuất nền; lịch Beat 08:00 hoạt động |
| `W08-T03` | Cấu hình Redis Cache cho Dashboard & Upload `Attachment` an toàn (≤ 5 MB) | T8 | `TODO` | 3h | Số liệu đo tốc độ trước/sau cache + kiểm tra chặn file sai chuẩn |
| `W08-T04` | Trả lời 6 câu hỏi Tuần 8 & Xuất báo cáo `week-08.md` | T8 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-08.md` |
| `W09-T01` | Xây dựng Layout kế thừa `base.html`, Bootstrap 5, Navbar & Flash Messages | T9 | `TODO` | 2.5h | Khung giao diện thống nhất có gắn CSRF header cho HTMX |
| `W09-T02` | Dựng đủ 5 màn hình chính theo Wireframe Tuần 3 & tích hợp tìm kiếm/cập nhật động HTMX | T9 | `TODO` | 5.5h | Lọc/tìm kiếm/đổi trạng thái mượt không reload trang, responsive mobile |
| `W09-T03` | Thực hành JS `fetch` gọi API, trả lời 6 câu hỏi Tuần 9 & Xuất báo cáo `week-09.md` | T9 | `TODO` | 2h | `docs/progress/weekly-reports/week-09.md` |
| `W10-T01` | Viết Multi-stage `Dockerfile` (dùng `uv`, non-root) & `docker-compose.yml` 5 services | T10 | `TODO` | 4h | `docker compose up` dựng thành công `web`, `worker`, `beat`, `db`, `redis` có healthcheck |
| `W10-T02` | Thiết lập GitHub Actions CI (Ruff + pytest với Postgres) & đẩy image lên GHCR | T10 | `TODO` | 4h | Pipeline CI xanh trên mỗi PR, image có tag phiên bản trên GHCR |
| `W10-T03` | Trả lời 6 câu hỏi Tuần 10 & Xuất báo cáo `week-10.md` | T10 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-10.md` |
| `W11-T01` | Bảo mật VPS Linux (`deploy` user, SSH, `ufw`) & cấu hình Gunicorn + Nginx + HTTPS Certbot | T11 | `TODO` | 4.5h | Website chạy HTTPS an toàn, vượt qua `manage.py check --deploy` |
| `W11-T02` | Thiết lập CD tự động, `/healthz/`, tích hợp Sentry & Uptime Monitor | T11 | `TODO` | 3h | Merge `main` tự deploy, nhận được cảnh báo lỗi thử nghiệm trên Sentry |
| `W11-T03` | Viết script `backup.sh`, diễn tập Backup → Xóa → Restore & viết Runbook vận hành | T11 | `TODO` | 3h | Khôi phục dữ liệu thành công + hoàn chỉnh `docs/deployment/operations.md` |
| `W11-T04` | Trả lời 6 câu hỏi Tuần 11 & Xuất báo cáo `week-11.md` | T11 | `TODO` | 1.5h | `docs/progress/weekly-reports/week-11.md` |
| `W12-T01` | Đóng băng tính năng, rà soát bảo mật/test tổng thể & sửa lỗi tồn đọng | T12 | `TODO` | 3.5h | Toàn bộ test xanh, production hoạt động ổn định |
| `W12-T02` | Hoàn thiện README, Swagger, Runbook, Slide Demo (5–7 trang) & Kịch bản bảo vệ | T12 | `TODO` | 3.5h | Đủ 5 hạng mục nộp trước buổi bảo vệ theo giáo trình |
| `W12-T03` | Phiên Bảo vệ Capstone giả lập 30 phút (5 câu hỏi hội đồng) & Báo cáo tổng kết `week-12.md` | T12 | `TODO` | 2.5h | Biên bản bảo vệ, đánh giá cuối khóa & `docs/progress/weekly-reports/week-12.md` |
