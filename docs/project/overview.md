# Tổng Quan Dự Án — Mini TicketDesk

## 1. Bài toán thực tế
**Mini TicketDesk** là hệ thống tiếp nhận, phân luồng và xử lý yêu cầu hỗ trợ nội bộ (IT Helpdesk / Internal Support). Thay vì tiếp nhận yêu cầu rời rạc qua chat hoặc email dễ thất lạc và không đo lường được thời gian phản hồi (SLA), hệ thống tập trung hóa toàn bộ vòng đời xử lý một yêu cầu hỗ trợ (Ticket) từ lúc tạo mới cho đến khi đóng và thống kê báo cáo.

## 2. Đối tượng sử dụng & Vai trò (Actors)
1. **Khách hàng / Nhân viên gửi yêu cầu (`customer`):** Tạo ticket, đính kèm ảnh/tài liệu minh họa, theo dõi tiến độ và trao đổi bình luận trên các ticket của chính mình.
2. **Nhân viên hỗ trợ (`agent`):** Tiếp nhận các ticket được phân công, trao đổi với người gửi, cập nhật trạng thái xử lý (`in_progress`, `resolved`) và đính kèm tài liệu phản hồi.
3. **Quản lý bộ phận hỗ trợ (`manager`):** Theo dõi toàn bộ ticket, phân công (`assign`) người xử lý, đóng ticket (`closed`), giám sát Dashboard SLA/ticket quá hạn và xuất báo cáo Excel định kỳ.

## 3. Các nhóm chức năng cốt lõi
1. **Người dùng & Phân quyền:** Custom `User` model với 3 vai trò, đăng ký/đăng nhập/đăng xuất (Web Session & REST JWT), kiểm soát truy cập ở tầng dữ liệu (`get_queryset`) và object permission.
2. **Vòng đời Ticket:** Tạo mới, xem danh sách/chi tiết, gán nhân viên xử lý, kiểm soát máy trạng thái hợp lệ (`new` → `in_progress` → `resolved` → `closed`), bình luận và lưu lịch sử thay đổi.
3. **File đính kèm an toàn:** Upload ảnh/tài liệu (`png`, `jpg`, `pdf`, `docx`), giới hạn dung lượng ≤ 5 MB, lưu trữ tách biệt khỏi database.
4. **Thông báo & Tác vụ định kỳ:** Gửi email bất đồng bộ qua Celery + Redis (kích hoạt sau `transaction.on_commit`, có cơ chế retry), Celery Beat quét và nhắc ticket quá hạn hằng ngày.
5. **Dashboard & Xuất báo cáo:** Thống kê theo trạng thái, nhân viên xử lý và SLA (có Redis Cache 5 phút + chiến lược xóa cache khi dữ liệu đổi); xuất file Excel chạy nền bằng `openpyxl`.
6. **REST API chuẩn OpenAPI:** Toàn bộ nghiệp vụ mở qua DRF API có JWT, phân trang, lọc, tìm kiếm, sắp xếp, tài liệu Swagger UI tự động (`drf-spectacular`) và bộ kiểm thử Bruno/Postman.

## 4. Giá trị kỹ thuật đạt được qua dự án
Dự án không dừng ở CRUD cơ bản mà giải quyết trực diện các bài toán thực chiến của một Backend Engineer:
- Kiến trúc tách tầng **Service Layer** dùng chung giữa Web, REST API và Background Worker.
- Phòng chống **IDOR**, **CSRF**, **Race Condition** (`select_for_update`) và tối ưu hiệu năng truy vấn **N+1** trên tập dữ liệu **10.000+ bản ghi**.
- Quy trình phát triển chuyên nghiệp: Conventional Commits, Pull Request Review, `pytest` coverage ≥ 70% tầng nghiệp vụ, Docker multi-stage, GitHub Actions CI/CD, triển khai VPS HTTPS, giám sát lỗi Sentry và diễn tập khôi phục bản sao lưu PostgreSQL.
