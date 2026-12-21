# Sổ Tay Ghi Chú Django Core (`docs/learning/django-notes.md`)

Lưu trữ các ghi chú cốt lõi về kiến trúc Django MVT, vòng đời Request/Middleware, tách Settings đa môi trường, Custom User Model, CBV/FBV, Service Layer, Template & HTMX, Celery integration (từ **Tuần 3, 4, 8, 9**).

## Các chủ đề sẽ cập nhật
- [ ] Tuần 3–4: Cấu trúc `config/settings/{base,dev,test,prod}.py`, Custom `User` model và phân tầng `services.py`.
- [ ] Tuần 4: Bảo vệ phân quyền bằng `TicketQuerysetMixin` (`get_queryset`) và cơ chế CSRF.
- [ ] Tuần 8: Phối hợp Celery + Redis, `transaction.on_commit`, Celery Beat và Redis Cache invalidation.
- [ ] Tuần 9: Kế thừa Django Template và cơ chế partial rendering với HTMX (`HX-Request`).
