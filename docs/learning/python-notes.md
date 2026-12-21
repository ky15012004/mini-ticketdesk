# Sổ Tay Ghi Chú Python (`docs/learning/python-notes.md`)

Lưu trữ các ghi chú cốt lõi về Python 3.12 (Type Hints, `@dataclass`, Context Manager, Exception Handling, `logging`, `pathlib`, `uv`, `ruff`) rút ra trong quá trình thực hành từ **Tuần 1**.

## Các chủ đề sẽ cập nhật
- [x] Tuần 1: Type Hints hiện đại (`list[Sale]`, `str | None`), `@dataclass(frozen=True)` & `@property`, xử lý ngoại lệ tường minh `(KeyError, ValueError, TypeError)` và cấu hình `logging`.
- [x] Tuần 1: Cấu hình `pyproject.toml` (`pythonpath = ["src"]`), `ruff` và `.pre-commit-config.yaml` (`ruff-check` + `ruff-format`).

## Ghi chú Tuần 01 — Môi trường & Terminal
- **Bảo mật khóa SSH Linux (`chmod 600`):** Chỉ chủ sở hữu được đọc/ghi khóa riêng (`rw-------`); OpenSSH từ chối khóa nếu quyền quá rộng.
- **Virtualenv ngoài OneDrive (`UV_PROJECT_ENVIRONMENT`):** Trỏ `.venv` về `%USERPROFILE%\.venvs\ticketdesk` để tránh OneDrive khóa file và giảm tốc độ I/O.