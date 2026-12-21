# Hệ Thống Bộ Nhớ & Context Cho AI Mentor (`.ai/`)

Thư mục `.ai/` đóng vai trò là **bộ nhớ dài hạn (persistent context)** của dự án **Mini TicketDesk**, đảm bảo quá trình mentoring 12 tuần luôn nhất quán kể cả khi mở phiên hội thoại mới hoặc chuyển đổi công cụ AI.

## Thứ tự đọc bắt buộc khi bắt đầu mỗi phiên làm việc mới

Trước khi hướng dẫn, viết code hay cập nhật bất kỳ nội dung nào, AI Mentor **bắt buộc** đọc theo thứ tự:

1. `.ai/README.md` (file này)
2. `.ai/project-context.md` — Bối cảnh cốt lõi, giáo trình gốc, kiến trúc, stack và hồ sơ năng lực học viên.
3. `.ai/working-rules.md` — Quy tắc giảng dạy, viết code, review, debug, Git và quản trị tài liệu.
4. `.ai/current-session.md` — Trạng thái phiên gần nhất (đang ở giai đoạn/tuần nào, task nào đang mở, vướng mắc hiện tại).
5. `.ai/handoff.md` — Biên bản bàn giao giữa các phiên làm việc và các ràng buộc không được tự ý thay đổi.
6. `.ai/skills.md` — Danh mục AI Skills/Plugins đã kiểm tra và phạm vi quyền hạn.
7. `docs/progress/current-status.md` — Bức tranh tiến độ tổng thể 12 tuần.
8. `docs/progress/task-board.md` — Danh sách và trạng thái chi tiết từng task (`D00-Txx`, `W01-Txx` ... `W12-Txx`).

## Nguyên tắc bất biến

- **Giáo trình nguồn ưu tiên số 1:** `Rainscales – Giáo trình Full-stack Python/Django – v2.0 – 10/2026` (Google Docs ID: `1r-ToEhx-gu_r6Ivu-vRAUPw0HlWeSbRhz2mXIsRGXbk`).
- **Trung thực tuyệt đối với trạng thái thực tế:** Không đánh dấu `DONE` cho bất kỳ task hay checklist nào khi học viên chưa thực hiện hoặc chưa có kết quả kiểm chứng thực tế.
- **Bảo mật:** Không bao giờ lưu mật khẩu thật, API key, JWT secret hoặc SSH private key vào bất kỳ file Markdown nào trong `.ai/` và `docs/`.
