# Hướng Dẫn Triển Khai Production (`docs/deployment/deployment-guide.md`)

> **Trạng thái:** Khung chuẩn bị cho **Tuần 10 & Tuần 11** theo Giáo trình Rainscales v2.0.

## Checklist Triển Khai Bắt Buộc (Tuần 11)
- [ ] Hardening VPS Linux: Tạo user `deploy`, dùng SSH Key, tắt `PermitRootLogin` & `PasswordAuthentication`, bật `ufw` chỉ mở cổng `22`, `80`, `443`.
- [ ] Cấu hình `config/settings/prod.py`: `DEBUG = False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `SECURE_PROXY_SSL_HEADER`, `SESSION_COOKIE_SECURE = True`, `CSRF_COOKIE_SECURE = True`, `SECURE_HSTS_SECONDS`.
- [ ] Vượt qua lệnh kiểm tra bảo mật `python manage.py check --deploy --settings=config.settings.prod` không còn cảnh báo nghiêm trọng.
- [ ] Đóng gói và chạy bằng Docker Compose (`web`, `worker`, `beat`, `db`, `redis`) với Gunicorn chỉ bind nội bộ `127.0.0.1:8000`.
- [ ] Cấu hình Nginx Reverse Proxy phục vụ `/static/`, `/media/`, giới hạn `client_max_body_size 10M` và cấp chứng chỉ HTTPS qua Certbot.
- [ ] Thiết lập script `deploy.sh` chạy migration an toàn và kiểm tra `/healthz/` tự động sau mỗi lần phát hành.
