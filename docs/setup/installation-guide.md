# Hướng Dẫn Cài Đặt & Hoàn Thiện Môi Trường Ngày 0 (`docs/setup/installation-guide.md`)

Tài liệu này tóm tắt các bước hoàn thiện phần còn thiếu dựa trên kết quả khảo sát thực tế trong `docs/setup/environment.md` (không cài lại `uv`, `git`, `docker`, `VS Code` đã hoạt động tốt trên máy).

---

## Nhóm 1: Bổ sung Python 3.12 qua `uv` (Giữ nguyên Python 3.14/3.15 hiện có)
- **Công dụng:** Đảm bảo đúng phiên bản chuẩn của Giáo trình Rainscales v2.0 và tương thích tối đa với toàn bộ hệ sinh thái Django 5.2 LTS, DRF, Celery, `psycopg`.
- **Lệnh cài đặt:**
  ```powershell
  uv python install 3.12
  ```
- **Cách kiểm tra & Kết quả mong đợi:**
  ```powershell
  uv python list --only-installed
  ```
  Xuất hiện dòng `cpython-3.12.x-...` bên cạnh `3.14.3` và `3.15.2`.

---

## Nhóm 2: Cấu hình Git & SSH Key kết nối GitHub
- **Công dụng:** Đẩy code, mở Pull Request mà không cần nhập mật khẩu/token thủ công.
- **Lệnh kiểm tra cấu hình hiện tại:**
  ```powershell
  git config --global --list
  ssh -T git@github.com
  ```
- **Kết quả mong đợi:** Thông báo `Hi <username>! You've successfully authenticated, but GitHub does not provide shell access.`
- **Nếu chưa có SSH Key:** Tạo bằng `ssh-keygen -t ed25519 -C "email-cua-ban"`, thêm public key (`.pub`) vào `GitHub > Settings > SSH and GPG keys`.

---

## Nhóm 3: Khởi chạy PostgreSQL 16 & Redis 7 bằng Docker
- **Công dụng:** Cung cấp CSDL quan hệ chính và message broker/cache đúng chuẩn giáo trình mà không làm bẩn hệ điều hành host.
- **Lệnh khởi chạy (Mở Docker Desktop trước khi chạy):**
  ```powershell
  docker run -d --name pg -e POSTGRES_PASSWORD=dev -p 5432:5432 postgres:16
  docker run -d --name redis -p 6379:6379 redis:7
  ```
  *(Lưu ý bảo mật: Mật khẩu `dev` theo Mục 3.7 giáo trình chỉ dùng cho container phát triển cục bộ trên máy cá nhân, tuyệt đối không mở cổng ra mạng ngoài và không dùng cho staging/production).*
- **Cách kiểm tra:**
  ```powershell
  docker ps
  ```
- **Lỗi thường gặp & Cách khắc phục:**
  - *Lỗi kết nối daemon:* Docker Desktop chưa khởi động xong → Mở Docker Desktop đợi trạng thái Engine running.
  - *Lỗi cổng `5432` đã bị chiếm (`port is already allocated`):* Máy đã có dịch vụ PostgreSQL cài trực tiếp đang chạy nền → Dừng service PostgreSQL trên Windows (`Services.msc`) hoặc kiểm tra bằng `netstat -ano | findstr :5432`.

---

## Nhóm 4: Cấu hình VS Code Extensions & Ruff Formatter
- **Extensions bắt buộc:**
  1. `ms-python.python` (Python)
  2. `ms-python.vscode-pylance` (Pylance)
  3. `charliermarsh.ruff` (Ruff)
  4. `batisteo.vscode-django` (Django)
  5. `eamodio.gitlens` (GitLens)
  6. `ms-azuretools.vscode-docker` (Docker)
  7. `EditorConfig.EditorConfig` (EditorConfig)
- **Cấu hình Settings JSON theo giáo trình (Mục 3.4):**
  ```json
  {
    "[python]": {
      "editor.defaultFormatter": "charliermarsh.ruff",
      "editor.formatOnSave": true,
      "editor.codeActionsOnSave": {
        "source.organizeImports": "explicit"
      }
    },
    "python.analysis.typeCheckingMode": "basic",
    "files.trimTrailingWhitespace": true
  }
  ```

---

## Nhóm 5: Công cụ giao diện DBeaver & Bruno (hoặc Postman)
- **DBeaver (`dbeaver.io`):** Tạo kết nối PostgreSQL tới `Host: localhost`, `Port: 5432`, `Database: postgres`, `Username: postgres`.
- **Bruno (`usebruno.com`) hoặc Postman:** Dùng để lưu trữ bộ collection kiểm thử REST API (Bruno lưu collection dạng file text ngay trong Git rất tiện để quản lý phiên bản).
