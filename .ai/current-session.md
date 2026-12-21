# Trạng Thái Phiên Làm Việc Hiện Tại (`.ai/current-session.md`)

- **Ngày cập nhật gần nhất:** `2026-12-21`
- **Giai đoạn hiện tại:** Giai đoạn 1 — Nền tảng & Phân tích.
- **Tuần đang học:** `Tuần 01 — Công cụ và nền tảng làm việc` *(Ngày 0 đã hoàn thành 100%)*.
- **Task vừa hoàn thành:**
  - Toàn bộ giai đoạn chuẩn bị (`PREP-01` → `PREP-03`) và toàn bộ **Checklist Ngày 0 (`D00-T01` → `D00-T06`)**: Python `3.12.12`, `uv 0.10.7`, SSH GitHub (`ky15012004`), Docker `postgres:16` + `redis:7`, VS Code 7 extensions + Ruff, DBeaver kết nối `localhost:5432`, chốt dùng Postman, test thử Django `5.2.20` + `pytest 9.2.0`.
  - Lập kế hoạch chi tiết Tuần 01 tại `docs/progress/week-01-plan.md`.
- **Task đang thực hiện (`IN_PROGRESS`):**
  - `W01-T01`: Onboarding quy trình Sprint, cấu hình `UV_PROJECT_ENVIRONMENT` tách `.venv` khỏi OneDrive & ôn tập 20 lệnh Linux Terminal cốt lõi.
  - `W01-T02`: Khởi tạo Git repository tại `TICKETDESK`, tạo commit khởi tạo chuẩn Conventional Commits, đẩy nhánh `main` và `develop` lên GitHub (`ky15012004`) và thực hành rebase/conflict.
- **Vấn đề / Lưu ý đang mở:**
  1. Thư mục dự án đang đặt tại `c:\Users\lengo\OneDrive\Documents\TICKETDESK` (nằm trong OneDrive trên Windows 11). Cần thống nhất với học viên:
     - Chạy lệnh phát triển qua **WSL2 (Ubuntu)** (khuyến nghị của giáo trình Mục 3.2) hay chạy trực tiếp trên **Windows + `uv` + Docker Desktop**.
     - Nếu chạy trong thư mục OneDrive, nên đặt biến môi trường `UV_PROJECT_ENVIRONMENT` trỏ `.venv` ra ngoài OneDrive (ví dụ `C:\Users\lengo\.venvs\ticketdesk`) để tránh OneDrive đồng bộ hàng nghìn file thư viện gây khóa file và chậm máy.
  2. Trong thư mục gốc đang có sẵn một thư mục con rỗng `SonofTcketDesk` (chưa đụng tới cho đến khi học viên xác nhận xóa hoặc giữ).
- **Việc cần làm tiếp theo:**
  1. Xác nhận kết quả khảo sát công cụ hiện có trong `docs/setup/environment.md`.
  2. Hướng dẫn hoàn tất từng mục còn thiếu trong **Checklist Ngày 0** (`D00-T02` → `D00-T06`).
  3. Sau khi Checklist Ngày 0 đạt 100%, chuyển sang buổi học đầu tiên của **Tuần 1 (`W01-T01`)**.
