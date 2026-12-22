# Mini TicketDesk

Internal IT Support Ticket Management System built with **Python 3.12**, **Django 5.2 LTS**, **PostgreSQL 16**, **Redis 7**, and a sleek dark/light SaaS web interface.

## Tech Stack
- **Language & Package Manager:** Python 3.12 · `uv`
- **Backend Framework:** Django 5.2 LTS · `django-environ` · `psycopg` (PostgreSQL 16)
- **Testing & Code Quality:** `pytest` · `pytest-django` · `ruff` · `pre-commit`
- **Infrastructure:** Docker (PostgreSQL 16 & Redis 7)

## Repository Layout
```text
mini-ticketdesk/
├── .github/                 # Pull Request template & CI workflows
├── docker/                  # Container & deployment configs
├── src/
│   ├── manage.py
│   ├── config/              # Multi-environment settings (base, dev, test, prod)
│   ├── apps/
│   │   ├── accounts/        # Role, Department & Custom User model
│   │   └── tickets/         # Ticket lifecycle, Comment, Attachment, History & RBAC views
│   ├── static/              # Dark/Light SaaS stylesheet (ticketdesk.css)
│   └── templates/           # Django HTML templates
├── tests/                   # Project-level test suite
├── .env.example             # Environment variable template
└── pyproject.toml           # Dependencies, pytest & Ruff configuration
```

## Quick Start (Local Development)

```bash
# 1. Install dependencies (Python 3.12)
uv sync --python 3.12

# 2. Run database migrations & seed demo data
uv run python src/manage.py migrate
uv run python src/manage.py seed_initial_data

# 3. Start development server
uv run python src/manage.py runserver
```

Open `http://127.0.0.1:8000` and sign in with one of the local demo accounts (password: `devpass123`):
- `quanly01` (`manager` + superuser)
- `nhanvien01` (`agent`)
- `khach01` / `khach02` (`customer`)

## Running Tests & Linter

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```
