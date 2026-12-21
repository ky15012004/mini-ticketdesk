# Danh Mục Kịch Bản Kiểm Thử (`docs/testing/test-cases.md`)

> **Trạng thái:** Khung theo dõi ánh xạ từ **Acceptance Criteria (Tuần 2)** sang **Automated Tests (Tuần 7)**.

## Ma trận theo dõi kịch bản kiểm thử trọng yếu (Dự kiến)

| Mã TC | Nhóm nghiệp vụ | Kịch bản kiểm thử | Kết quả kỳ vọng | File Test | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `TC-AUTH-01` | Xác thực API | Gọi `POST /api/tickets/` khi chưa đăng nhập | Trả về `401 Unauthorized` | `test_api.py` | `TODO` |
| `TC-PERM-01` | Phân quyền danh sách | `customer` A gọi `GET /api/tickets/` khi hệ thống có cả ticket của B | Chỉ trả về đúng các ticket do A tạo | `test_api.py` | `TODO` |
| `TC-PERM-02` | Chống IDOR | `customer` A truy cập `GET /api/tickets/{id_cua_B}/` | Trả về `404 Not Found` (không lộ sự tồn tại) | `test_api.py` | `TODO` |
| `TC-PERM-03` | Phân quyền quản lý | `agent` hoặc `customer` gọi `POST /api/tickets/{id}/assign/` | Trả về `403 Forbidden` | `test_api.py` | `TODO` |
| `TC-SVC-01` | Gán ticket hợp lệ | `manager` gán ticket đang ở trạng thái `new` cho một `agent` | `assignee` được gán, `status` chuyển sang `in_progress` | `test_services.py` | `TODO` |
| `TC-SVC-02` | Chặn ticket đã đóng | Gán người xử lý cho ticket đang ở trạng thái `closed` | Ném `TicketClosedError` / API trả `409 Conflict` | `test_services.py` | `TODO` |
| `TC-UPLOAD-01` | Kiểm soát đính kèm | Upload file > 5 MB hoặc đuôi `.exe`/`.sh` | Bị từ chối bởi Validator (`400 Bad Request`) | `test_attachments.py` | `TODO` |
