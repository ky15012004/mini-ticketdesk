# Nhật Ký Học Tập & Phát Triển Hằng Ngày (`docs/progress/daily-log.md`)

> Quy tắc: Ghi lại ngắn gọn những công việc thực sự đã thực hiện, quyết định quan trọng, lỗi gặp phải và bước tiếp theo sau mỗi phiên làm việc. Không xóa lịch sử cũ.

---

## 2026-12-21 — Khởi động chương trình & Thiết lập Kế hoạch Tổng thể

- **Công việc đã thực hiện:**
  - Cài đặt và kết nối plugin chính thức `gdocs`, đọc toàn văn **Giáo trình Rainscales Full-stack Python/Django v2.0 (10/2026)** trực tiếp từ Google Docs.
  - Hoàn thành Báo cáo Giai đoạn 1: đối chiếu mục tiêu đào tạo, lộ trình 12 tuần, stack bắt buộc và các điểm lưu ý kỹ thuật.
  - Thực hiện khảo sát bước đầu môi trường máy tính Windows 11 (`AMD64`): ghi nhận đã có sẵn `uv 0.10.7`, `git 2.49.0`, `Docker 29.1.3`, `VS Code 1.150.0`, `wsl.exe` và Python `3.14.3` / `3.15.2` (chưa có Python `3.12`).
  - Rà soát 14 nhóm AI Skills trên nền tảng Antigravity và ghi nhận trung thực vào `.ai/skills.md`.
  - Khởi tạo đầy đủ hệ thống tài liệu Context (`.ai/`), Kế hoạch 12 tuần, Lộ trình chuyển đổi từ Spring Boot sang Django, Task Board và các khung tài liệu dự án trong `docs/`.
- **Quyết định kỹ thuật / Lưu ý:**
  - Giữ nguyên các bản Python 3.14/3.15 hiện có trên máy, sẽ cài bổ sung **Python 3.12** riêng thông qua `uv python install 3.12` ở Ngày 0.
  - Cần thống nhất với học viên phương án đặt `.venv` bên ngoài thư mục đồng bộ OneDrive (hoặc dùng WSL2 Ubuntu) để đảm bảo tốc độ và tránh lỗi khóa file.
- **Việc tiếp theo:**
  - Cùng học viên thực hiện và kiểm chứng từng mục trong **Checklist Ngày 0** (`D00-T01` → `D00-T06`).

### Cập nhật tiến độ Ngày 0 (2026-12-21 21:27)
- **Đã hoàn thành & kiểm chứng:**
  - `D00-T01`: Xác nhận đầy đủ môi trường Windows 11 + Docker Engine đang chạy + `DBeaver` đã có sẵn tại `AppData\Local\DBeaver` + `git config` đã có tên và email.
  - `D00-T02`: Đã cài đặt thành công `cpython-3.12.12-windows-x86_64-none` qua `uv` mà không làm ảnh hưởng đến Python `3.14.3` và `3.15.2` sẵn có.
- **Đang thực hiện tiếp theo:**
  - `D00-T03`: Đặt nhánh mặc định `main` cho Git và kiểm tra xác thực SSH tới GitHub.
  - `D00-T04`: Khởi chạy 2 container `pg` (`postgres:16`) và `redis` (`redis:7`) trên Docker Desktop.

### Cập nhật hoàn thiện tự động Ngày 0 (2026-12-21 21:43)
- **Đã thực thi & kiểm chứng thành công:**
  - Đặt `git config --global init.defaultBranch main`. Kiểm tra `~/.ssh` đã có sẵn cặp khóa `id_ed25519` / `id_ed25519.pub`, nhưng `ssh -T git@github.com` báo `Permission denied (publickey)` (cần học viên thêm public key vào tài khoản GitHub).
  - `D00-T04` (`DONE`): Tải và khởi chạy thành công container `pg` (`postgres:16`, cổng `5432`, `pg_isready` báo `accepting connections`) và `redis` (`redis:7`, cổng `6379`, `redis-cli ping` báo `PONG`).
  - `D00-T05` (Phần VS Code `DONE`): Cài bổ sung thành công 3 extensions còn thiếu (`batisteo.vscode-django v1.19.0`, `eamodio.gitlens v19.8.0`, `EditorConfig.EditorConfig v0.18.2`), hoàn tất đủ bộ 7 extensions và tạo `.vscode/settings.json` bật Ruff format-on-save.
  - `D00-T06` (`DONE`): Kiểm chứng thành công trên môi trường nháp với Python `3.12.12`: `django==5.2.20` (`System check identified no issues`), `psycopg==3.3.10`, `ruff==0.17.8` (`All checks passed!`) và `pytest==9.2.0` (`1 passed in 0.14s`).
- **2 bước thao tác giao diện ngắn chờ học viên xác nhận để khép lại Ngày 0:**
  1. Dán nội dung `id_ed25519.pub` lên GitHub SSH Keys để hoàn tất `D00-T03`.
  2. Mở DBeaver kết nối thử `localhost:5432` và xác nhận Bruno/Postman để hoàn tất `D00-T05`.

### Hoàn tất 100% Ngày 0 & Khởi động Tuần 01 (2026-12-21 21:57)
- **Đã hoàn thành & nghiệm thu (`DONE`):**
  - `D00-T03`: Kiểm chứng `ssh -T git@github.com` trả về `Hi ky15012004! You've successfully authenticated...`.
  - `D00-T05`: Học viên xác nhận đã kết nối DBeaver tới PostgreSQL `localhost:5432` thành công và chốt dùng Postman cho kiểm thử API.
  - **Checklist Ngày 0 chính thức đạt 6/6 hạng mục (`DONE`).**
- **Bắt đầu Tuần 01:**
  - Lập kế hoạch chi tiết Tuần 01 tại `docs/progress/week-01-plan.md`.
  - `W01-T01` (`DONE`): Đã thiết lập `UV_PROJECT_ENVIRONMENT = C:\Users\lengo\.venvs\ticketdesk`, dọn thư mục rỗng `SonofTcketDesk` và ghi nhận quy tắc `chmod 600` vào `docs/learning/python-notes.md`.
  - `W01-T02` (`IN_PROGRESS`): Đã `git init`, commit khởi tạo trên `main` (`ddf2095`), tạo nhánh `develop`, cấu hình `origin` (`git@github.com:ky15012004/mini-ticketdesk.git`) và thực hiện xong bài diễn tập `git rebase` giải quyết conflict trên `docs/learning/python-notes.md` (lịch sử thẳng `ddf2095 -> ed8b346 -> 2b33840`). Chỉ còn bước tạo repo trống `mini-ticketdesk` trên GitHub và `git push -u origin main develop`.
  - `W01-T03` (`DONE`): Tách nhánh `feature/TD-01-csv-report-cli` từ `develop`; khởi tạo `pyproject.toml` (Python 3.12, `uv.lock`, `.venv` tại `C:\Users\lengo\.venvs\ticketdesk`); xây dựng `src/csv_cli/` (`@dataclass(frozen=True) Sale`, `@property total`, `read_sales`, `summarize_sales`, `format_report`, `argparse` CLI, `logging` cảnh báo dòng lỗi). Chạy thực tế trên `sample_sales.csv` tổng hợp chuẩn `5,850,000.00` và bỏ qua an toàn 2 dòng sai dữ liệu.
  - `W01-T04` (`DONE`): Viết 5 unit tests theo mẫu AAA trong `tests/test_csv_cli.py` (dùng `tmp_path` & `caplog`), kết quả `5 passed in 0.17s`; `ruff check .` và `ruff format --check .` pass 100%; cấu hình `.pre-commit-config.yaml` (`ruff-check` + `ruff-format`) và cài hook vào `.git/hooks/pre-commit`.
  - `W01-T05` (`IN_PROGRESS`): Đang chờ tạo repo trống `mini-ticketdesk` trên GitHub để push các nhánh và mở Pull Request #1 vào `develop`.
