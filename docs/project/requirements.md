# Đặc Tả Yêu Cầu Dự Án (`docs/project/requirements.md`)

> **Trạng thái hiện tại:** Khung định hướng ban đầu từ Giáo trình Rainscales v2.0.
> **Lộ trình hoàn thiện chính thức:** Sẽ được học viên thực hiện đầy đủ qua buổi phỏng vấn giả lập, viết 10–15 User Stories (chuẩn INVEST) và tiêu chí nghiệm thu `Given / When / Then` tại **Tuần 2**.

## 1. Khung yêu cầu chức năng (Functional Requirements — Khởi tạo)

| Nhóm | Yêu cầu tổng quát | Tuần phân tích | Tuần hiện thực |
| :--- | :--- | :---: | :---: |
| **FR-01: Auth & Roles** | Quản lý tài khoản với 3 vai trò (`customer`, `agent`, `manager`), xác thực Session (Web) và JWT (API). | T2 | T4, T6 |
| **FR-02: Ticket CRUD** | Tạo, xem danh sách, xem chi tiết, cập nhật ticket; tự động gán `created_by` là người tạo. | T2 | T4, T6, T9 |
| **FR-03: Assignment & Lifecycle** | Quản lý gán nhân viên xử lý (`assign`), chuyển trạng thái đúng luồng, chặn thao tác bất hợp lệ trên ticket đã đóng (`409 Conflict`). | T2 | T4, T5, T6 |
| **FR-04: Comments & History** | Bình luận trao đổi trên ticket và ghi vết lịch sử thay đổi trạng thái/người xử lý. | T2 | T4, T6, T9 |
| **FR-05: Attachments** | Đính kèm file minh họa cho ticket với kiểm tra định dạng và giới hạn dung lượng ≤ 5 MB. | T2 | T8, T9 |
| **FR-06: Notifications & SLA** | Gửi email thông báo khi ticket thay đổi trạng thái/gán người xử lý; nhắc ticket quá hạn lúc 08:00 mỗi sáng. | T2 | T8 |
| **FR-07: Dashboard & Export** | Thống kê số lượng ticket theo trạng thái, nhân viên xử lý, SLA và xuất báo cáo Excel chạy nền. | T2 | T5, T8, T9 |

## 2. Khung yêu cầu phi chức năng (Non-Functional Requirements — Định hướng từ giáo trình)

1. **Hiệu năng (Performance):**
   - 95% request lấy danh sách ticket (phân trang 20 bản ghi/trang) phản hồi **< 500 ms** trên tập dữ liệu **10.000 ticket**.
   - Không tồn tại lỗi truy vấn N+1 trên các trang danh sách, chi tiết và API chính.
2. **Bảo mật (Security):**
   - `customer` tuyệt đối chỉ truy cập được ticket do chính mình tạo (truy cập ID của người khác qua Web hoặc API phải trả `404 Not Found` để chống lộ thông tin IDOR).
   - Mật khẩu băm an toàn, bảo vệ CSRF cho mọi request Web/HTMX thay đổi dữ liệu, bắt buộc HTTPS và `DEBUG=False` trên production.
3. **Độ tin cậy & Vận hành (Reliability & Operations):**
   - Tác vụ gửi email có cơ chế tự động retry với exponential backoff (tối đa 5 lần) và chỉ đẩy vào queue sau khi DB commit thành công (`transaction.on_commit`).
   - Sao lưu PostgreSQL tự động hằng ngày lúc 02:00 sáng, lưu trữ tối thiểu 14 ngày, thời gian khôi phục mục tiêu (RTO) **≤ 1 giờ**.

## 3. Khu vực dành cho đầu ra thực hành Tuần 2
- [ ] Danh sách Stakeholder & Biên bản phỏng vấn khách hàng (`W02-T01`, `W02-T02`).
- [ ] Bộ 10–15 User Stories đạt tiêu chí INVEST (`W02-T03`).
- [ ] Tiêu chí nghiệm thu `Given / When / Then` (bao gồm kịch bản thành công và kịch bản lỗi) cho từng Story (`W02-T04`).
