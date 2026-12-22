# Mini TicketDesk

Internal IT Support Ticket Management System built across the 12-week Full-stack Python/Django capstone program (**v1.0**).

## Live Deployment (Render Free Tier)
- **Web App (HTTPS):** https://mini-ticketdesk.onrender.com/
- **Swagger UI (OpenAPI):** https://mini-ticketdesk.onrender.com/api/docs/
- **Healthcheck:** https://mini-ticketdesk.onrender.com/healthz/

> Note: Render free tier sleeps after inactivity; the first request after idle may take ~30–50 seconds.

## Tech Stack
- **Language & Package Manager:** Python 3.12 · `uv`
- **Backend:** Django 5.2 LTS · Service Layer (`atomic`, `select_for_update`, `on_commit`) · PostgreSQL 16
- **REST API:** Django REST Framework · SimpleJWT · `django-filter` · `drf-spectacular` (OpenAPI/Swagger)
- **Async & Caching:** Celery 5.7 · Celery Beat (SLA reminders) · Redis 7 · `openpyxl` Excel export
- **Frontend:** Django Templates · Custom Template Tags · HTMX `2.0.3` (`hx-swap-oob`) · ES6+ `fetch()` · Dark/Light SaaS CSS
- **Testing & Quality:** `pytest` · `pytest-django` · `factory_boy` · `pytest-cov` (**97%**) · `ruff` · `mypy` · `pre-commit`
- **Deployment & Ops:** Multi-stage `Dockerfile` (non-root `app`, Gunicorn + WhiteNoise) · Docker Compose (5 services) · GitHub Actions CI/CD (GHCR + Render Deploy Hook) · Sentry SDK · `render.yaml`

## Repository Layout
```text
mini-ticketdesk/
├── .github/workflows/       # ci.yml (Postgres+Redis+GHCR) & cd.yml (Render hook)
├── docker/                  # entrypoint.sh, nginx template, backup/restore scripts, Postman
├── src/
│   ├── manage.py
│   ├── config/              # settings/{base,dev,test,prod}, celery.py, health.py, urls.py
│   ├── apps/
│   │   ├── accounts/        # Role, Department & Custom User model
│   │   └── tickets/         # Models, services, tasks, RBAC views, API, templatetags, tests
│   ├── static/              # ticketdesk.css & ticketdesk.js (ES6 fetch + mobile drawer)
│   └── templates/           # Semantic HTML5 + HTMX partials
├── tests/                   # Project-level tests (CSV CLI, /healthz/, prod deploy config)
├── Dockerfile               # Multi-stage production image
├── docker-compose.yml       # 5 services: db, redis, web, worker, beat
├── render.yaml              # Render.com free-tier Blueprint
└── pyproject.toml           # Dependencies, pytest, Ruff, coverage & mypy config
```

## Quick Start

### Option 1: Local Development (`uv`)
```bash
uv sync --python 3.12
uv run python src/manage.py migrate
uv run python src/manage.py seed_initial_data
uv run python src/manage.py runserver
```

### Option 2: Docker Compose (5 Services)
```bash
docker compose up -d --build
docker compose ps
```
`docker-compose.yml` enables `RUN_MIGRATIONS=1` and `SEED_DEMO_DATA=1` locally so `db`, `redis`, `web`, `worker`, and `beat` start ready to use (production keeps `SEED_DEMO_DATA=0` by default).

### Demo Accounts (Local / Seeded DB)
Password for all demo accounts: `devpass123`
- `quanly01` (`manager` + superuser — full access + `/admin/`)
- `nhanvien01` (`agent` — view/assign/update all tickets + `/admin/`)
- `khach01` / `khach02` (`customer` — own tickets only)

## Key Engineering Highlights
- **ORM Optimization (10,003 tickets):** Fixed N+1 queries (`243 -> 1` query, `519.77 ms -> 40.46 ms`) and `EXPLAIN ANALYZE` Index Scan (`0.030 ms`).
- **Redis Caching:** Dashboard stats improved from `128.89 ms` to `1.18 ms` (**109.5x** faster).
- **Security:** `get_queryset` RBAC/anti-IDOR (`404`), CSRF on HTMX, upload whitelist & ≤ 5 MB limit, `manage.py check --deploy` **0 issues**.
- **Container & DR:** `mini-ticketdesk:local` (`347 MB` disk / `76 MB` content, non-root `uid=999`), verified PostgreSQL `pg_dump` + SHA-256 + `pg_restore` drill.

## Running Quality Checks
```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src tests
uv run pytest --cov=src/apps --cov-report=term-missing
```
