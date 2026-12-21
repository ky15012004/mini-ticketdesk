# Nhật Ký Review Source Code (`docs/progress/review/code-review.md`)

Lưu trữ các biên bản review Pull Request / Source Code hằng tuần theo góc nhìn Senior Python/Django Developer.

## Checklist chuẩn khi Review mỗi Pull Request
1. **Đúng nghiệp vụ:** Đã thỏa mãn toàn bộ Acceptance Criteria (kể cả kịch bản lỗi/biên) chưa?
2. **Kiến trúc & Tổ chức:** Logic nghiệp vụ có nằm đúng ở `services.py` hay bị nhồi vào `views.py`/Serializer?
3. **Bảo mật & Phân quyền:** Đã lọc `get_queryset` theo user/role chưa? Có nguy cơ IDOR, CSRF, Mass Assignment (`read_only_fields`), lộ secret không?
4. **Hiệu năng & CSDL:** Có lỗi N+1 query không? Transaction và khóa dòng (`select_for_update`) đã dùng đúng chỗ chưa? Migration có an toàn không?
5. **Pythonic & Clean Code:** Type hints, đặt tên rõ nghĩa, hàm ngắn gọn (< 40 dòng), không dùng `except:` trống, dùng `logging` thay `print`, đạt chuẩn `ruff`.
6. **Kiểm thử:** Test có theo mẫu AAA, độc lập và kiểm tra đúng hành vi thực tế không?

---

## Lịch sử Review
- *(Chưa có PR nào — sẽ bắt đầu ghi nhận từ `W01-T05` ở Tuần 1).*
