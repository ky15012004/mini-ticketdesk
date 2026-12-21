# Trạng Thái Phiên Làm Việc Hiện Tại (`.ai/current-session.md`)

- **Ngày cập nhật gần nhất:** `2026-12-21`
- **Giai đoạn hiện tại:** Giai đoạn 1 — Nền tảng & Phân tích.
- **Tuần đang học:** `Tuần 01 — Công cụ và nền tảng làm việc` *(Ngày 0 đã hoàn thành 100%)*.
- **Task vừa hoàn thành:**
  - Toàn bộ **Ngày 0 (`D00-T01` → `D00-T06`)**: 6/6 hạng mục `DONE`.
  - `W01-T01` (`DONE`): Đã đặt `UV_PROJECT_ENVIRONMENT = C:\Users\lengo\.venvs\ticketdesk`, dọn `SonofTcketDesk`, ghi chú môi trường & `chmod 600`.
- **Task đang thực hiện (`IN_PROGRESS`):**
  - `W01-T02`: Đã hoàn tất toàn bộ phần Git cục bộ (`main`, `develop`, `origin`, diễn tập `rebase` conflict thành công). Chỉ còn bước tạo repo trống `mini-ticketdesk` trên GitHub (`ky15012004`) và chạy `git push -u origin main develop`.
- **Vấn đề / Lưu ý đang mở:**
  1. Thư mục dự án đang đặt tại `c:\Users\lengo\OneDrive\Documents\TICKETDESK` (nằm trong OneDrive trên Windows 11). Cần thống nhất với học viên:
     - Chạy lệnh phát triển qua **WSL2 (Ubuntu)** (khuyến nghị của giáo trình Mục 3.2) hay chạy trực tiếp trên **Windows + `uv` + Docker Desktop**.
     - Nếu chạy trong thư mục OneDrive, nên đặt biến môi trường `UV_PROJECT_ENVIRONMENT` trỏ `.venv` ra ngoài OneDrive (ví dụ `C:\Users\lengo\.venvs\ticketdesk`) để tránh OneDrive đồng bộ hàng nghìn file thư viện gây khóa file và chậm máy.
  2. Trong thư mục gốc đang có sẵn một thư mục con rỗng `SonofTcketDesk` (chưa đụng tới cho đến khi học viên xác nhận xóa hoặc giữ).
- **Việc cần làm tiếp theo:**
  1. Xác nhận kết quả khảo sát công cụ hiện có trong `docs/setup/environment.md`.
  2. Hướng dẫn hoàn tất từng mục còn thiếu trong **Checklist Ngày 0** (`D00-T02` → `D00-T06`).
  3. Sau khi Checklist Ngày 0 đạt 100%, chuyển sang buổi học đầu tiên của **Tuần 1 (`W01-T01`)**.
