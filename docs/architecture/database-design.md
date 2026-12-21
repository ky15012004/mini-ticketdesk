# Thiết Kế Cơ Sở Dữ Liệu & ERD (`docs/architecture/database-design.md`)

> **Trạng thái:** Khung chuẩn bị cho **Tuần 3 (`W03-T01`)**. Chưa chốt schema cuối cùng để học viên trực tiếp phân tích chuẩn hóa 1NF–3NF và tự vẽ ERD trước khi đối chiếu với *Hình 2 (ERD tham khảo)* trong giáo trình.

## 1. Các nguyên tắc thiết kế CSDL bắt buộc áp dụng
1. **Chuẩn hóa dữ liệu hợp lý (1NF – 3NF):** Mỗi thông tin lưu một nơi; phi chuẩn hóa có chủ đích (nếu có) chỉ thực hiện khi đo được nhu cầu hiệu năng và phải ghi ADR.
2. **Custom User ngay từ đầu (`accounts.User`):** Khai báo `AUTH_USER_MODEL = "accounts.User"` trước khi chạy bất kỳ migration nào.
3. **Lựa chọn `on_delete` có chủ đích nghiệp vụ:**
   - `PROTECT`: Không cho xóa danh mục (`Category`) khi vẫn còn ticket thuộc danh mục đó.
   - `SET_NULL`: Khi nhân viên hỗ trợ (`assignee`) nghỉ việc/bị xóa, ticket trở về trạng thái chưa có người nhận thay vì mất dữ liệu.
   - `CASCADE`: Xóa các thành phần phụ thuộc chặt vào vòng đời ticket (ví dụ `Comment`, `Attachment`) theo chính sách dữ liệu.
4. **Ràng buộc & Chỉ mục ở tầng Database (Tuần 5):**
   - Sử dụng `models.Index` cho các tổ hợp cột thường xuyên lọc và sắp xếp (ví dụ `["status", "-created_at"]`).
   - Sử dụng `models.CheckConstraint(condition=..., name=...)` (chuẩn Django 5.1+) để bảo vệ tính toàn vẹn dữ liệu ngay trong PostgreSQL.

## 2. Khu vực dành cho đầu ra Tuần 3 (`W03-T01`)
- [ ] Sơ đồ ERD v0 & v1 (Mermaid `erDiagram` + link dbdiagram.io/draw.io).
- [ ] Đặc tả chi tiết từng bảng, kiểu dữ liệu, khóa ngoại, ràng buộc và chỉ mục dự kiến.
