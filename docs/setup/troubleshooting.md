# Xử Lý Sự Cố Môi Trường & Cài Đặt (`docs/setup/troubleshooting.md`)

Lưu lại các sự cố thực tế về môi trường trong quá trình cài đặt và phát triển trên máy cá nhân để tra cứu nhanh.

## Các tình huống thường gặp ở Ngày 0 (Theo giáo trình & thực tế Windows)

| Triệu chứng / Lỗi | Nguyên nhân phổ biến | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| Lệnh `uv sync` hoặc `pytest` báo `PermissionDenied` / file bị khóa trên Windows | Thư mục `.venv` nằm trong vùng đồng bộ trực tiếp của **OneDrive** nên OneDrive đang quét/khóa file thực thi | Đặt biến môi trường `UV_PROJECT_ENVIRONMENT` trỏ ra thư mục ngoài OneDrive (ví dụ `C:\Users\<user>\.venvs\ticketdesk`) hoặc chuyển workspace sang WSL2 (`~/projects/ticketdesk`). |
| `Bind for 0.0.0.0:5432 failed: port is already allocated` | Đã có PostgreSQL cài trực tiếp trên Windows đang chiếm cổng `5432` | Dừng service `postgresql-x64-*` trong Windows Services hoặc đổi cổng ánh xạ host (và cập nhật `DATABASE_URL` tương ứng). |
| `error during connect: ... dockerDesktopLinuxEngine` | Docker Desktop chưa bật hoặc WSL2 backend chưa khởi động | Mở ứng dụng Docker Desktop, chờ biểu tượng góc trái chuyển sang xanh (Engine running). |
| `git@github.com: Permission denied (publickey)` | Chưa tạo SSH key hoặc chưa thêm nội dung file `.pub` lên tài khoản GitHub | Kiểm tra `~/.ssh/id_ed25519.pub`, dán lên GitHub Settings > SSH keys rồi thử lại `ssh -T git@github.com`. |
