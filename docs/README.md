# Hệ Thống Tài Liệu Dự Án & Đào Tạo (`docs/`)

Thư mục `docs/` lưu trữ toàn bộ kế hoạch học tập 12 tuần, tài liệu phân tích – thiết kế hệ thống **Mini TicketDesk**, kết quả khảo sát môi trường, nhật ký tiến độ hằng ngày, Task Board và các báo cáo đánh giá hằng tuần.

## Cấu trúc danh mục tài liệu

| Phân mục | Đường dẫn | Mục đích sử dụng |
| :--- | :--- | :--- |
| **1. Tổng quan & Kế hoạch dự án** | `docs/project/` | Tổng quan bài toán (`overview.md`), yêu cầu (`requirements.md`), phạm vi MVP (`scope.md`) và **Kế hoạch triển khai 12 tuần (`roadmap.md`)**. |
| **2. Kiến trúc & Thiết kế** | `docs/architecture/` | Thiết kế tổng thể (`system-design.md`), ERD/Database (`database-design.md`), đặc tả REST API (`api-design.md`) và quyết định kiến trúc ADR (`technical-decisions.md`). |
| **3. Lộ trình & Ghi chú học tập** | `docs/learning/` | Lộ trình chuyển đổi từ **Java/Spring Boot sang Python/Django** (`learning-roadmap.md`) và sổ tay kiến thức chuyên sâu theo từng mảng công nghệ. |
| **4. Quản lý Tiến độ & Báo cáo** | `docs/progress/` | Trạng thái tổng thể (`current-status.md`), **Task Board (`task-board.md`)**, nhật ký hằng ngày (`daily-log.md`), backlog (`backlog.md`), review và báo cáo tuần (`weekly-reports/`). |
| **5. Môi trường & Cài đặt (Ngày 0)** | `docs/setup/` | Kết quả khảo sát máy thực tế (`environment.md`), hướng dẫn cài đặt (`installation-guide.md`), sổ tay lệnh (`commands.md`) và xử lý lỗi môi trường (`troubleshooting.md`). |
| **6. Kiểm thử & Chất lượng** | `docs/testing/` | Chiến lược kiểm thử theo kim tự tháp test (`test-strategy.md`) và danh mục kịch bản test (`test-cases.md`). |
| **7. Triển khai & Vận hành** | `docs/deployment/` | Hướng dẫn deploy VPS (`deployment-guide.md`), Runbook vận hành (`operations.md`) và quy trình backup/restore (`backup-recovery.md`). |

## Quy tắc bảo trì tài liệu
1. Mọi thay đổi tiến độ phải phản ánh đúng kết quả thực tế đã kiểm chứng.
2. Không xóa báo cáo tuần cũ trong `docs/progress/weekly-reports/` và không xóa lịch sử trong `docs/progress/daily-log.md`.
3. Không ghi mật khẩu, secret key, access token vào bất kỳ file tài liệu nào.
