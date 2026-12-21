# Hồ Sơ Khảo Sát Môi Trường & Checklist Ngày 0 (`docs/setup/environment.md`)

Cập nhật khảo sát thực tế: `2026-12-21`

## 1. Thông tin hệ thống đã khảo sát thực tế
- **Hệ điều hành:** Microsoft Windows 11 (`Microsoft Windows NT 10.0.26300.0`)
- **Kiến trúc CPU:** `AMD64` (`x86_64`), 4 Logical Processors
- **Thư mục dự án hiện tại:** `c:\Users\lengo\OneDrive\Documents\TICKETDESK`
- **WSL:** Đã có binary `C:\WINDOWS\system32\wsl.exe` *(cần kiểm tra distro Ubuntu bên trong nếu chọn làm việc qua WSL2)*.

> **Lưu ý quan trọng về OneDrive:** Thư mục dự án đang nằm trong `OneDrive\Documents`. Để tránh OneDrive đồng bộ hàng chục nghìn file nhỏ của môi trường ảo `.venv` gây khóa file và chậm I/O, khi làm việc trực tiếp trên Windows chúng ta nên đặt `UV_PROJECT_ENVIRONMENT` ra ngoài OneDrive (ví dụ `C:\Users\lengo\.venvs\ticketdesk`), hoặc đặt source code chạy trong filesystem Linux của WSL2 (`~/projects/ticketdesk`) như khuyến nghị tại Mục 3.2 giáo trình.

## 2. Hiện trạng các công cụ phát triển trên máy

| Công cụ | Yêu cầu giáo trình | Kết quả khảo sát thực tế | Đánh giá & Hành động tiếp theo |
| :--- | :--- | :--- | :--- |
| **uv** | Bản mới nhất | Đã cài: `uv 0.10.7` (`C:\Users\lengo\.local\bin\uv.exe`) | **Đạt** — Không cần cài lại. |
| **Python** | **Python 3.12** | **Đã cài:** `cpython-3.12.12` (cùng `3.14.3` & `3.15.2` được giữ nguyên) | **Đạt** — Đã xác nhận `C:\Users\lengo\.local\bin\python3.12.exe`. |
| **Git** | Đã cài + SSH GitHub | **Đã xác thực:** `git 2.49.0.windows.1`, `init.defaultBranch = main`, SSH GitHub tài khoản `ky15012004` thành công | **Đạt** — `ssh -T git@github.com` xác thực thành công. |
| **Docker Desktop** | Chạy Postgres 16 & Redis 7 | **Đã chạy:** Container `pg` (`postgres:16`, cổng `5432`, `accepting connections`) & `redis` (`redis:7`, cổng `6379`, `PONG`) | **Đạt** — Cả 2 dịch vụ nền đã hoạt động ổn định. |
| **VS Code** | IDE + 7 Extensions + Ruff format | **Đã cài đủ:** `VS Code 1.150.0` + đủ 7 extensions chuẩn giáo trình + `.vscode/settings.json` | **Đạt** — Ruff linter/formatter (`ruff 0.17.8`) đã kiểm chứng chạy xanh. |
| **PostgreSQL (Host)** | Chạy qua Docker (không cài trực tiếp) | Chạy qua container `pg` (`postgres:16`) | **Đạt** — `pg_isready -U postgres` thành công. |
| **Redis (Host)** | Chạy qua Docker (không cài trực tiếp) | Chạy qua container `redis` (`redis:7`) | **Đạt** — `redis-cli ping` trả về `PONG`. |
| **DBeaver** | Kết nối xem CSDL PostgreSQL | **Đã kết nối thành công** vào PostgreSQL `localhost:5432` | **Đạt** — Học viên đã xác nhận kết nối thành công. |
| **Bruno / Postman** | Gọi và lưu bộ kiểm thử API | Sử dụng **Postman** (thiết lập collection ở Tuần 6) | **Đạt** — Đã chốt công cụ kiểm thử API là Postman. |

## 3. Checklist Nghiệm Thu Ngày 0 (Chỉ đánh dấu `[x]` khi đã kiểm chứng)

- [x] **1. Python 3.12 & uv:** Đã xác nhận `uv 0.10.7` và `cpython-3.12.12-windows-x86_64-none` hoạt động.
- [x] **2. Git & SSH GitHub:** `git 2.49.0`, `init.defaultBranch = main` và `ssh -T git@github.com` đã xác thực thành công (`Hi ky15012004!`).
- [x] **3. Docker Containers:** `docker ps` xác nhận `pg` (`postgres:16`, `5432`) và `redis` (`redis:7`, `6379`) đang `Up` và phản hồi tốt (`pg_isready` + `PONG`).
- [x] **4. VS Code & Ruff:** Đã cài đủ 7 extensions (Python, Pylance, Ruff, Django `v1.19.0`, GitLens `v19.8.0`, Containers, EditorConfig `v0.18.2`) và tạo `.vscode/settings.json` bật Ruff format-on-save.
- [x] **5. DBeaver & API Client:** DBeaver đã kết nối thành công `localhost:5432`; đã chốt dùng Postman cho kiểm thử API.
- [x] **6. Chạy thử Django & pytest:** Đã kiểm chứng trên Python `3.12.12` với `django==5.2.20` (`System check identified no issues` + trang chào mừng `200 OK`), `ruff==0.17.8` (`All checks passed!`) và `pytest==9.2.0` (`1 passed`).

> **Kết luận Ngày 0:** **HOÀN THÀNH 100% (6/6 hạng mục)** vào ngày `2026-12-21`. Đủ điều kiện chính thức bước vào **Tuần 01**.
