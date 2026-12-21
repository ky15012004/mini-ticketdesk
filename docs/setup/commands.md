# Sổ Tay Lệnh Thường Dùng (`docs/setup/commands.md`)

Tổng hợp nhanh các lệnh làm việc chuẩn với `uv`, Django, `pytest`, Ruff, Celery và Docker xuyên suốt 12 tuần.

## 1. Quản lý Python & Package với `uv` (Tương đương Maven/Gradle bên Java)
```bash
uv python install 3.12                 # Cài Python 3.12
uv sync                                # Cài toàn bộ dependencies từ uv.lock
uv add django djangorestframework      # Thêm thư viện runtime
uv add --dev pytest pytest-django ruff # Thêm thư viện dev/test
uv run python --version                # Chạy lệnh bên trong môi trường ảo của dự án
```

## 2. Lệnh Django thường dùng (Từ Tuần 4)
```bash
uv run python src/manage.py runserver
uv run python src/manage.py makemigrations
uv run python src/manage.py migrate
uv run python src/manage.py createsuperuser
uv run python src/manage.py check --deploy --settings=config.settings.prod
```

## 3. Kiểm thử & Chất lượng code (Từ Tuần 1 & Tuần 7)
```bash
uv run ruff check .                    # Kiểm tra lỗi lint
uv run ruff format .                   # Định dạng code tự động
uv run pytest                          # Chạy bộ kiểm thử
uv run pytest --cov=apps --cov-report=term-missing
```

## 4. Docker & Dịch vụ nền
```bash
docker start pg redis                  # Bật lại Postgres & Redis mỗi ngày làm việc
docker ps                              # Kiểm tra container đang chạy
docker compose up -d --build           # Chạy toàn bộ hệ thống (Tuần 10)
docker compose logs -f web worker      # Xem log trực tiếp
```
