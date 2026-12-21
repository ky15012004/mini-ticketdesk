# Đặc Tả Thiết Kế REST API (`docs/architecture/api-design.md`)

> **Trạng thái:** Quy ước chuẩn bị cho **Tuần 3 (`W03-T02`)** và hiện thực ở **Tuần 6**.

## 1. Quy ước thiết kế RESTful theo Giáo trình Rainscales v2.0
- **Resource naming:** Danh từ số nhiều (`/api/tickets/`, `/api/categories/`).
- **Hành động nghiệp vụ đặc thù (không khớp CRUD đơn thuần):** Tách thành custom action rõ nghĩa (`POST /api/tickets/{id}/assign/`, `POST /api/tickets/{id}/close/`).
- **Bảng mã trạng thái HTTP chuẩn:**
  - `200 OK` / `201 Created` / `204 No Content`
  - `400 Bad Request`: Dữ liệu gửi lên không hợp lệ.
  - `401 Unauthorized`: Chưa đăng nhập hoặc JWT không hợp lệ / hết hạn.
  - `403 Forbidden`: Đã đăng nhập nhưng vai trò không đủ quyền thực hiện hành động.
  - `404 Not Found`: Không tồn tại resource (hoặc resource thuộc khách hàng khác đã bị lọc ở `get_queryset` nhằm chống dò IDOR).
  - `409 Conflict`: Cú pháp hợp lệ nhưng xung đột với trạng thái hiện tại của resource (ví dụ: cố gán nhân viên cho ticket đã đóng).
- **Định dạng phản hồi lỗi nghiệp vụ thống nhất:**
  ```json
  {
    "detail": "Ticket đã đóng",
    "code": "ticket_closed"
  }
  ```

## 2. Khu vực dành cho đầu ra Tuần 3 (`W03-T02`)
- [ ] Bảng đặc tả đầy đủ tối thiểu **10 endpoints** (Method, URL, Query/Body Params, Role được phép, Response `2xx` & Error codes).
- [ ] Quy ước phân trang (`PageNumberPagination`, `PAGE_SIZE = 20`), bộ lọc, tìm kiếm và sắp xếp.
