# Kế Hoạch Tổng Thể 12 Tuần — Mini TicketDesk (`docs/project/roadmap.md`)

Tài liệu này là **Master Plan** thực thi dự án **Mini TicketDesk** bám sát 100% **Giáo trình Rainscales Full-stack Python/Django v2.0 (10/2026)**, kết hợp với phương pháp đối chiếu nền tảng **Java/Spring Boot** của học viên.

---

## 1. Kiến trúc lộ trình tổng quát

```mermaid
flowchart LR
    D0["Ngày 0: Chuẩn bị Môi trường"] --> P1["Giai đoạn 1 (T1–T3): Nền tảng, Phân tích & Thiết kế"]
    P1 --> P2["Giai đoạn 2 (T4–T8): Backend Django, ORM, DRF, Test & Celery"]
    P2 --> P3["Giai đoạn 3 (T9–T11): Giao diện HTMX, Docker/CI & Deploy VPS"]
    P3 --> P4["Giai đoạn 4 (T12): Đóng băng, Hoàn thiện & Bảo vệ Capstone"]
```

- **Nhịp độ Sprint hằng tuần:**
  - **Thứ Hai (Planning):** Rà soát mục tiêu tuần, chia nhỏ task `Wxx-Txx`, ước lượng thời gian, xác định sản phẩm đầu ra.
  - **Thứ Ba – Thứ Năm (Development):** Học lý thuyết cốt lõi (đối chiếu Spring Boot ↔ Django), thực hành code trên nhánh `feature/TD-*`, viết test, commit nhỏ theo Conventional Commits.
  - **Thứ Sáu (Review, Demo & Retro):** Mở Pull Request vào `develop`, review code theo 8 mục Definition of Done, demo kết quả, trả lời **6 câu hỏi kiểm tra cuối tuần** và xuất **Báo cáo tuần (`week-XX.md`)**.
  - **Tự học ngoài giờ:** 3–4 giờ/tuần theo danh mục tài liệu chính thức của từng tuần.

---

## 2. Chi tiết kế hoạch từng giai đoạn & từng tuần

### Giai đoạn Chuẩn bị — Ngày 0: Khảo sát & Cài đặt Môi trường
- **Mục tiêu:** Đảm bảo toàn bộ công cụ phát triển hoạt động đồng bộ, không ảnh hưởng môi trường cũ trên máy.
- **Công việc chính:**
  1. Kiểm tra thực tế OS (Windows 11 / WSL2), cấu hình tách `.venv` an toàn khỏi OneDrive.
  2. Cài đặt và xác nhận Python 3.12 qua `uv` (`uv python install 3.12`).
  3. Cấu hình Git và SSH key kết nối GitHub (`ssh -T git@github.com`).
  4. Khởi chạy container PostgreSQL 16 (`5432`) và Redis 7 (`6379`) trên Docker Desktop.
  5. Cấu hình VS Code extensions (Python, Pylance, Ruff, Django, GitLens, Docker, EditorConfig) + format on save.
  6. Kết nối DBeaver tới PostgreSQL, cài Bruno/Postman, chạy thử Django welcome page & `pytest` mẫu.
- **Đầu ra bắt buộc:** Hoàn thành 100% Checklist Ngày 0 trong `docs/setup/environment.md`.

---

### Giai đoạn 1 — Nền tảng & Phân tích (Tuần 1 – Tuần 3)

#### Tuần 01: Công cụ và nền tảng làm việc
- **Mục tiêu:** Thuần thục quy trình làm việc hằng ngày với Linux terminal, Git branching/rebase, viết code Python chuẩn mực có kiểu tĩnh và kiểm thử tự động.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Onboarding quy trình Sprint & Rubric; rà soát Checklist Ngày 0; luyện 20 lệnh Linux terminal thiết yếu.
  - *Thứ 3:* Quy trình Git (`main ← develop ← feature/*`), Conventional Commits, `merge` vs `rebase`, xử lý conflict thực tế.
  - *Thứ 4:* Python chuẩn cho lập trình viên từ Java sang: Type Hints, `@dataclass`, context manager, custom exception, `logging`, `pathlib`; viết bài tập CLI đọc & tổng hợp CSV.
  - *Thứ 5:* Thiết lập `pytest`, `ruff` và `.pre-commit-config.yaml`; viết unit test cho CLI (kể cả dòng dữ liệu lỗi).
  - *Thứ 6:* Mở Pull Request đầu tiên vào `develop`, thực hiện code review, sửa theo góp ý, merge PR, trả lời 6 câu hỏi kiểm tra Tuần 1 và lập báo cáo `week-01.md`.
- **Đầu ra:** Repo Git chuẩn quy ước + CLI Python đọc CSV có test xanh + PR đầu tiên được merge.

#### Tuần 02: Phân tích yêu cầu
- **Mục tiêu:** Chuyển hóa bài toán Mini TicketDesk từ ý tưởng sang tài liệu yêu cầu rõ ràng, đo lường và kiểm thử được.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Xác định Stakeholder, Actor (`customer`, `agent`, `manager`), ranh giới trong/ngoài phạm vi hệ thống.
  - *Thứ 3:* Phiên phỏng vấn khách hàng giả lập (Mentor đóng vai trưởng bộ phận hỗ trợ "khó tính"); lập biên bản phỏng vấn & danh sách câu hỏi mở.
  - *Thứ 4:* Viết 10–15 User Stories đạt chuẩn **INVEST**, gom nhóm theo Epic nghiệp vụ.
  - *Thứ 5:* Viết Acceptance Criteria dạng `Given / When / Then` (bao gồm cả happy path và kịch bản lỗi/biên); đặc tả yêu cầu phi chức năng định lượng (< 500 ms, phân quyền, backup).
  - *Thứ 6:* Phân loại ưu tiên **MoSCoW**, chốt phạm vi MVP v1, trả lời 6 câu hỏi kiểm tra Tuần 2 và lập báo cáo `week-02.md`.
- **Đầu ra:** Hồ sơ yêu cầu `docs/project/requirements.md` & `docs/project/scope.md` phiên bản v1 được duyệt.

#### Tuần 03: Thiết kế hệ thống
- **Mục tiêu:** Chốt toàn bộ thiết kế dữ liệu, đặc tả API, kiến trúc phân tầng và giao diện khung trước khi viết code dự án.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Mô hình hóa dữ liệu, chuẩn hóa 1NF–3NF, xác định quan hệ 1–1 / 1–n / n–n; vẽ ERD v0.
  - *Thứ 3:* Thiết kế REST API chuẩn resource: ≥ 10 endpoints, HTTP methods, status codes (`200/201/204/400/401/403/404/409`), phân trang và cấu trúc JSON lỗi thống nhất (`detail`, `code`).
  - *Thứ 4:* Thiết kế kiến trúc Django chia app theo nghiệp vụ (`accounts`, `tickets`, `notifications`), tầng `services.py`, quy hoạch thư mục `src/`; viết ít nhất 1 ADR (`ADR-001` về PostgreSQL, `ADR-002` về cấu trúc `src/` & Service Layer).
  - *Thứ 5:* Vẽ Wireframe 5 màn hình chính; review chéo và hoàn thiện ERD v1 (đối chiếu với ERD tham khảo của giáo trình).
  - *Thứ 6:* Phiên Bảo vệ Thiết kế với Mentor; chốt bản thiết kế v1, trả lời 6 câu hỏi kiểm tra Tuần 3 và lập báo cáo `week-03.md`.
- **Đầu ra:** Bộ tài liệu `docs/architecture/{database-design,api-design,system-design,technical-decisions}.md` + Wireframe được duyệt. *(Nguyên tắc: Chưa duyệt thiết kế thì chưa code Tuần 4).*

---

### Giai đoạn 2 — Backend Django (Tuần 4 – Tuần 8)

#### Tuần 04: Django Core — Từ Model tới View
- **Mục tiêu:** Xây dựng khung ứng dụng Django hoàn chỉnh có tách môi trường settings, Custom User, CRUD Ticket, Admin và phân quyền theo vai trò.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Nắm vững luồng xử lý Request của Django (Middleware → URLconf → View → Model → Template) đối chiếu với Spring MVC; thực hành nhanh khung MVT.
  - *Thứ 3:* Khởi tạo dự án Mini TicketDesk trong `src/`, tách `config/settings/{base,dev,test,prod}.py` dùng `django-environ`, tạo `accounts.User` (3 roles) ngay từ migration đầu tiên.
  - *Thứ 4:* Hiện thực Model `Category`, `Ticket`, `Comment` (dùng `TextChoices`/`IntegerChoices`, chọn `on_delete` có chủ đích: `PROTECT`, `CASCADE`, `SET_NULL`); cấu hình Django Admin chuyên nghiệp.
  - *Thứ 5:* Xây dựng URL, Form/ModelForm, Class-Based Views (`ListView`, `DetailView`, `CreateView`, `UpdateView`) cho CRUD Ticket.
  - *Thứ 6:* Tích hợp đăng nhập/đăng xuất, lọc phân quyền dữ liệu trong `get_queryset`, tạo dữ liệu mẫu, trả lời 6 câu hỏi kiểm tra Tuần 4 và lập báo cáo `week-04.md`.
- **Đầu ra:** Mini TicketDesk chạy được ở local với đầy đủ CRUD Web, Admin và phân quyền 3 vai trò.

#### Tuần 05: ORM nâng cao và PostgreSQL
- **Mục tiêu:** Làm chủ Django ORM trên PostgreSQL, viết truy vấn thống kê chuẩn xác, triệt tiêu lỗi N+1 và chống race condition.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Ôn tập SQL JOIN/GROUP BY, kết nối và thao tác `psql` với container PostgreSQL 16.
  - *Thứ 3:* Chuyển hẳn Mini TicketDesk sang PostgreSQL; làm chủ Lazy QuerySet, `filter`, `exclude`, `Q`, `F`.
  - *Thứ 4:* Sử dụng `values`, `annotate`, `aggregate`, `Subquery` xây dựng dữ liệu thống kê Dashboard (theo trạng thái và theo nhân viên hỗ trợ).
  - *Thứ 5:* Viết management command `seed_tickets` tạo 10.000 ticket (`bulk_create`); cài `django-debug-toolbar`, phát hiện & sửa ≥ 3 điểm N+1 bằng `select_related`/`prefetch_related`; thêm Composite Index & `CheckConstraint`; đo `EXPLAIN ANALYZE`.
  - *Thứ 6:* Hiện thực `services.assign_ticket` với `@transaction.atomic` + `select_for_update()` + `save(update_fields=...)`; viết báo cáo so sánh số query/thời gian trước & sau tối ưu; trả lời 6 câu hỏi kiểm tra Tuần 5 và lập báo cáo `week-05.md`.
- **Đầu ra:** Hệ thống chạy trên PostgreSQL 16 + Báo cáo đo lường tối ưu hiệu năng truy vấn trên 10.000 ticket.

#### Tuần 06: REST API với Django REST Framework
- **Mục tiêu:** Cung cấp hệ thống REST API an toàn, tuân thủ đặc tả Tuần 3, có tài liệu OpenAPI tự động và kiểm chứng chống IDOR.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Thiết kế `Serializer` / `ModelSerializer`, kiểm soát `read_only_fields` và custom validation.
  - *Thứ 3:* Xây dựng `ViewSet` & `DefaultRouter`; tích hợp phân trang, `django-filter`, `SearchFilter`, `OrderingFilter`.
  - *Thứ 4:* Cấu hình xác thực JWT (`djangorestframework-simplejwt`); viết custom permissions (`IsStaffOrOwnerReadOnly`, `IsManager`) kết hợp lọc `get_queryset`.
  - *Thứ 5:* Viết custom `@action` cho nghiệp vụ `assign` và `close` (gọi chung `services.py`, chuyển exception nghiệp vụ thành `409 Conflict`); tích hợp `drf-spectacular` (Swagger UI) và tạo bộ request Bruno/Postman.
  - *Thứ 6:* Kiểm thử bảo mật thực tế (IDOR đổi ID trên URL, thiếu/hết hạn token, payload sai), đối chiếu với đặc tả Tuần 3, trả lời 6 câu hỏi kiểm tra Tuần 6 và lập báo cáo `week-06.md`.
- **Đầu ra:** REST API đầy đủ + Swagger UI (`/api/docs/`) + Collection kiểm thử Bruno/Postman.

#### Tuần 07: Testing và chất lượng code
- **Mục tiêu:** Xây dựng lưới an toàn bằng bộ test tự động bám sát tiêu chí nghiệm thu Tuần 2 và chuẩn hóa chất lượng code bằng công cụ tĩnh.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Kim tự tháp test & mẫu AAA (Arrange – Act – Assert); cấu hình `pytest-django` và `config/settings/test.py` tối ưu tốc độ (`MD5PasswordHasher`, `locmem.EmailBackend`).
  - *Thứ 3:* Xây dựng `UserFactory`, `CategoryFactory`, `TicketFactory` với `factory_boy` & `faker` (`vi_VN`); viết unit/integration test cho Model và tầng `services.py`.
  - *Thứ 4:* Viết bộ API test toàn diện với `APIClient` (401 chưa đăng nhập, 403 sai vai trò, 404 chống IDOR, 409 gán ticket đã đóng, dữ liệu biên) chuyển hóa trực tiếp từ `Given/When/Then` Tuần 2.
  - *Thứ 5:* Đo `pytest --cov`, nâng coverage tầng nghiệp vụ đạt **≥ 70%**; rà soát toàn bộ codebase với `ruff` và `mypy`; thực hành phiên tự review & Mentor review sâu.
  - *Thứ 6:* Refactor code sạch theo nhận xét review, thảo luận phân biệt test tốt vs test hình thức, trả lời 6 câu hỏi kiểm tra Tuần 7 và lập báo cáo `week-07.md`.
- **Đầu ra:** Bộ test xanh toàn diện (coverage nghiệp vụ ≥ 70%) + Codebase đạt chuẩn lint/type-check.

#### Tuần 08: Tác vụ nền và tích hợp
- **Mục tiêu:** Tách các tác vụ tốn thời gian và tác vụ định kỳ ra chạy nền đáng tin cậy với Celery + Redis; bổ sung cache và upload file an toàn.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Kiến trúc Celery + Redis Broker (đối chiếu với Kafka Consumer Group); cấu hình `config/celery.py` và chạy worker đầu tiên.
  - *Thứ 3:* Viết task gửi email thông báo khi đổi trạng thái/gán ticket: truyền `ticket_id`, cấu hình `autoretry_for` + `retry_backoff`, kích hoạt qua `transaction.on_commit`; kiểm chứng bằng Mailpit local.
  - *Thứ 4:* Xây dựng tính năng xuất báo cáo Excel chạy nền (`openpyxl`) và cấu hình **Celery Beat** quét nhắc ticket quá hạn lúc 08:00 sáng hằng ngày.
  - *Thứ 5:* Cấu hình Redis Cache cho thống kê Dashboard (`cache.get_or_set` + chiến lược `invalidate_stats` khi ticket thay đổi, đo thời gian phản hồi trước/sau); xây dựng model & API/form upload `Attachment` (chỉ nhận `png/jpg/pdf/docx`, ≤ 5 MB).
  - *Thứ 6:* Chuẩn hóa structured logging, phân tích kịch bản lỗi SMTP / worker chạy trùng (idempotency), trả lời 6 câu hỏi kiểm tra Tuần 8 và lập báo cáo `week-08.md`.
- **Đầu ra:** Celery Worker & Beat chạy ổn định (email + xuất Excel + nhắc quá hạn) + Redis Cache + Upload đính kèm an toàn.

---

### Giai đoạn 3 — Giao diện & DevOps (Tuần 9 – Tuần 11)

#### Tuần 09: Frontend căn bản (Django Template + HTMX)
- **Mục tiêu:** Hoàn thiện giao diện người dùng trực quan, tương tác mượt mà không cần SPA phức tạp.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Chuẩn hóa Semantic HTML5, bố cục CSS Flexbox & Grid.
  - *Thứ 3:* Thiết lập `base.html`, thanh điều hướng theo vai trò, hiển thị flash messages, tích hợp Bootstrap 5 và cấu hình `hx-headers` gửi kèm CSRF token cho HTMX.
  - *Thứ 4:* Hiện thực 3 màn hình trọng tâm theo wireframe Tuần 3: Danh sách ticket, Chi tiết ticket (kèm bình luận & đính kèm), Tạo ticket mới.
  - *Thứ 5:* Hiện thực 2 màn hình còn lại (Đăng nhập & Dashboard thống kê); tích hợp **HTMX** cho tìm kiếm/lọc động (`hx-get`, `delay:300ms`, trả partial template `_table.html`) và cập nhật trạng thái/phân công không tải lại trang.
  - *Thứ 6:* Tinh chỉnh hiển thị responsive trên màn hình điện thoại, thực hành JS `fetch` cơ bản, trả lời 6 câu hỏi kiểm tra Tuần 9 và lập báo cáo `week-09.md`.
- **Đầu ra:** Giao diện 5 màn hình Mini TicketDesk hoạt động trơn tru, có tương tác động HTMX và hiển thị tốt trên di động.

#### Tuần 10: Docker và CI/CD
- **Mục tiêu:** Đóng gói toàn bộ hệ thống chạy đồng nhất bằng một lệnh duy nhất và tự động hóa kiểm tra chất lượng trên mọi Pull Request.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Viết Multi-stage `Dockerfile` sử dụng `uv` (`builder` → `runtime`), `collectstatic` và chạy Gunicorn dưới user non-root (`app`).
  - *Thứ 3:* Viết `docker-compose.yml` phối hợp 5 services (`web`, `worker`, `beat`, `db`, `redis`) kèm named volume `pgdata` và `healthcheck` (`pg_isready`).
  - *Thứ 4:* Rà soát nguyên tắc 12-Factor App, chuẩn hóa `.env.example`, kiểm chứng dựng lại từ đầu trên môi trường sạch chỉ bằng `docker compose up`.
  - *Thứ 5:* Thiết lập GitHub Actions CI (`.github/workflows/ci.yml`) tự động dựng service PostgreSQL 16, chạy `ruff check`, `ruff format --check` và `pytest --cov` cho mọi PR/push.
  - *Thứ 6:* Tự động build & đẩy Docker image gắn tag commit SHA/version lên GitHub Container Registry (GHCR), cấu hình Branch Protection cho `main`/`develop`, trả lời 6 câu hỏi kiểm tra Tuần 10 và lập báo cáo `week-10.md`.
- **Đầu ra:** Hệ thống Docker Compose 5 services hoàn chỉnh + Pipeline CI xanh trên GitHub + Image trên GHCR.

#### Tuần 11: Deploy và vận hành
- **Mục tiêu:** Đưa Mini TicketDesk lên môi trường VPS thực tế an toàn, có HTTPS, cảnh báo lỗi tự động và khả năng khôi phục thảm họa đã được kiểm chứng.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Hardening VPS Linux: tạo user `deploy`, cấu hình SSH key, tắt `PermitRootLogin` & `PasswordAuthentication`, bật tường lửa `ufw` (chỉ mở cổng `22`, `80`, `443`), cài Docker.
  - *Thứ 3:* Cấu hình Nginx làm reverse proxy đứng trước Gunicorn (`127.0.0.1:8000`), phục vụ `/static/` & `/media/`, giới hạn `client_max_body_size`, cấp chứng chỉ HTTPS miễn phí với Certbot; hoàn thiện `config/settings/prod.py` và vượt qua `manage.py check --deploy`.
  - *Thứ 4:* Xây dựng endpoint `/healthz/` kiểm tra kết nối DB, viết script `deploy.sh` chạy migration an toàn và tích hợp CD tự động từ GitHub Actions khi merge vào `main`.
  - *Thứ 5:* Tích hợp **Sentry** thu thập ngoại lệ production, thiết lập Uptime Monitor và thực hành tra cứu log tập trung qua `docker compose logs`.
  - *Thứ 6:* Viết `backup.sh` (`pg_dump` lúc 02:00 sáng, giữ 14 ngày); **diễn tập thực tế: backup → xóa dữ liệu thử → `pg_restore`**; hoàn thiện tài liệu **Runbook vận hành**; trả lời 6 câu hỏi kiểm tra Tuần 11 và lập báo cáo `week-11.md`.
- **Đầu ra:** Mini TicketDesk chạy thật trên Production có HTTPS & Sentry + Biên bản diễn tập Backup/Restore + Runbook vận hành.

---

### Giai đoạn 4 — Capstone & Bảo vệ (Tuần 12)

#### Tuần 12: Hoàn thiện Capstone, Demo Production & Bảo vệ
- **Mục tiêu:** Đóng gói sản phẩm và hồ sơ kỹ thuật ở mức sẵn sàng bàn giao thực tế và bảo vệ thành công trước hội đồng kỹ thuật.
- **Lịch thực thi (Thứ 2 → Thứ 6):**
  - *Thứ 2:* Code freeze (đóng băng tính năng mới); rà soát bảo mật, sửa các bug tồn đọng và chạy lại toàn bộ bộ kiểm thử trên môi trường staging/production.
  - *Thứ 3:* Hoàn thiện đồng bộ bộ hồ sơ bàn giao: `README.md` chuẩn, tài liệu API Swagger, tài liệu kiến trúc/ERD/ADR, Runbook vận hành và Slide bảo vệ (5–7 trang).
  - *Thứ 4:* Tổng duyệt kịch bản Demo trực tiếp trên production theo dòng chảy User Story; luyện tập phản biện kỹ thuật (bao gồm bài toán scale 100x dữ liệu và xử lý sự cố lúc 2 giờ sáng).
  - *Thứ 5:* Phiên Bảo vệ Capstone giả lập (30 phút: 10' Demo production → 5' Kiến trúc & ADR → 10' Phản biện kỹ thuật chuyên sâu với Mentor → 5' Tự đánh giá & Technical Debt).
  - *Thứ 6:* Tổng kết đánh giá toàn khóa theo Rubric 5 tiêu chí (100 điểm), định hướng lộ trình mở rộng hậu thực tập (TypeScript/React, System Design, Clean Architecture, Cloud) và xuất báo cáo tổng kết `week-12.md`.
- **Đầu ra:** Sản phẩm Production hoàn chỉnh + Bộ hồ sơ kỹ thuật đầy đủ + Báo cáo đánh giá tổng kết 12 tuần.
