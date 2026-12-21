# Sổ Tay Ghi Chú PostgreSQL & Django ORM (`docs/learning/database-notes.md`)

Lưu trữ kiến thức và kết quả đo đạc thực tế về thiết kế CSDL, chuẩn hóa 1NF–3NF, Lazy QuerySet, `Q`/`F`/`annotate`/`aggregate`, xử lý lỗi N+1 (`select_related` vs `prefetch_related`), đánh Index, đọc `EXPLAIN ANALYZE` và khóa dòng `select_for_update` (từ **Tuần 3 & Tuần 5**).

## Các chủ đề sẽ cập nhật
- [ ] Tuần 3: Nguyên tắc chuẩn hóa & lựa chọn `on_delete` (`PROTECT`, `SET_NULL`, `CASCADE`).
- [ ] Tuần 5: Số liệu đo đạc trước và sau khi tối ưu N+1 & Index trên 10.000 bản ghi `Ticket`.
- [ ] Tuần 5: Xử lý Race Condition bằng `@transaction.atomic` + `select_for_update()` + `save(update_fields=[...])`.
