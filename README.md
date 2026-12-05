<div align="center">

# 🔮 AI Ops — Monitoring & Alerting Platform

**Production-grade backend for real-time service monitoring, intelligent alert generation, and incident lifecycle management.**

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.16-ff1709?style=for-the-badge&logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D?style=for-the-badge&logo=redis&logoColor=white)](https://redis.io/)
[![Celery](https://img.shields.io/badge/Celery-5.6-37814A?style=for-the-badge&logo=celery&logoColor=white)](https://docs.celeryq.dev/)
[![Docker](https://img.shields.io/badge/Docker-Supported-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Caddy](https://img.shields.io/badge/Caddy-2-1F88C0?style=for-the-badge&logo=caddy&logoColor=white)](https://caddyserver.com/)
[![Railway](https://img.shields.io/badge/Railway-Previous_Deployment-0B0D0E?style=for-the-badge&logo=railway&logoColor=white)](https://railway.app/)
[![OCI](https://img.shields.io/badge/OCI-In_Progress-F80000?style=for-the-badge&logo=oracle&logoColor=white)](https://www.oracle.com/cloud/)
[![Resend](https://img.shields.io/badge/Resend-Email-000000?style=for-the-badge&logo=resend&logoColor=white)](https://resend.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 📖 Project Overview

**AI Ops** is a backend platform built with Django REST Framework that provides centralized monitoring and alerting for distributed services. It ingests structured logs from monitored services, automatically evaluates alert rules against incoming data, generates alerts with severity classification, and dispatches notifications through configurable channels.

The platform was previously deployed to **Railway** with PostgreSQL, Redis, Celery Worker, and Celery Beat as separate managed services, and is currently being prepared for a self-hosted **Oracle Cloud Infrastructure (OCI)** deployment (**In Progress**) using a six-service production Docker Compose stack fronted by **Caddy**. Production email delivery is powered by **Resend**.

### Business Problem

Modern infrastructure teams need a single pane of glass to monitor service health, detect anomalies, and manage incidents from detection through resolution. AI Ops provides:

- **Log Ingestion** — Centralized collection of monitoring logs from any service.
- **Automated Alert Generation** — Rule-based alert engine that detects errors and high-latency conditions.
- **Incident Lifecycle Management** — Structured workflow for acknowledging and resolving alerts.
- **Notification Dispatch** — Asynchronous email notifications via Resend API with Slack placeholder for future expansion.
- **Scheduled Cleanup** — Automated retention policies to prevent database bloat.

### High-Level Architecture

```
Client → DRF API → Views → Service Layer → Models/Database
                      ↓
               Celery Worker → Alert Engine → Notification Service → Email Service → Resend API
                      ↑
               Celery Beat → Scheduled Cleanup Tasks
                      ↑
                    Redis (Broker + Result Backend)
```

---

## 🌐 Live Deployment (Previous Deployment — Railway)

The previous cloud deployment on **Railway** is preserved below for reference:

> **Base URL:** `https://ai-ops-production-himanshu26.up.railway.app`

| Endpoint | Live URL |
|----------|----------|
| Health Check | [`/api/v1/health/`](https://ai-ops-production-himanshu26.up.railway.app/api/v1/health/) |
| Swagger UI | [`/api/v1/docs/`](https://ai-ops-production-himanshu26.up.railway.app/api/v1/docs/) |
| ReDoc | [`/api/v1/docs/redoc/`](https://ai-ops-production-himanshu26.up.railway.app/api/v1/docs/redoc/) |
| OpenAPI Schema | [`/api/v1/schema/`](https://ai-ops-production-himanshu26.up.railway.app/api/v1/schema/) |
| Accounts API | [`/api/v1/accounts/`](https://ai-ops-production-himanshu26.up.railway.app/api/v1/accounts/) |
| Monitoring API | [`/api/v1/monitoring/`](https://ai-ops-production-himanshu26.up.railway.app/api/v1/monitoring/) |
| Alerts API | [`/api/v1/alerts/`](https://ai-ops-production-himanshu26.up.railway.app/api/v1/alerts/) |
| Admin Panel | [`/admin/`](https://ai-ops-production-himanshu26.up.railway.app/admin/) |

---

## 📌 Project Status

The following capabilities are implemented and operational:

| Capability | Status |
|------------|:------:|
| Docker Support | ✅ |
| Docker Compose (Development) | ✅ |
| Docker Compose (Production) | ✅ |
| PostgreSQL | ✅ |
| Redis | ✅ |
| Celery | ✅ |
| Celery Beat | ✅ |
| Health Check API | ✅ |
| Docker Health Checks (PostgreSQL, Redis, Django Web) | ✅ |
| JWT Authentication | ✅ |
| Google OAuth 2.0 | ✅ |
| Email Verification | ✅ |
| Password Reset | ✅ |
| Refresh Tokens | ✅ |
| Logout | ✅ |
| Alert Engine | ✅ |
| Background Notifications (Resend) | ✅ |
| Cursor Pagination | ✅ |
| Advanced Filtering | ✅ |
| Swagger / OpenAPI | ✅ |
| Railway Deployment (Previous) | ✅ |
| Caddy Reverse Proxy (Local HTTPS Verified) | ✅ |
| OCI Self-Hosted Deployment | 🚧 In Progress |
| Gunicorn Configuration (`gunicorn.conf.py`) | ✅ |
| WhiteNoise Static Files | ✅ |
| Production Logging | ✅ |
| Django REST Framework | ✅ |
| Environment Configuration | ✅ |
| Custom User Model | ✅ |
| Production-grade Project Structure | ✅ |
| Comprehensive Test Suite (pytest) | ✅ |
| Factory-based Test Data (factory_boy) | ✅ |
| Unit Tests | ✅ |
| API Tests | ✅ |
| Integration Tests | ✅ |
| Code Coverage Reporting | ✅ |
| Performance Benchmarking Infrastructure | ✅ |
| Database Query Optimization | ✅ |
| PostgreSQL Trigram Search | ✅ |

---

## 📚 Documentation

The project includes comprehensive documentation resources:
- **API Documentation** — Swagger UI, ReDoc, OpenAPI Schema
- **Postman Collection** — Ready-to-import API collection
- **Architecture Diagrams** — System architecture, database schema, request flow
- **Testing Documentation** — Screenshots of test execution and coverage reports
- **Testing Reports** — Text-based pytest and coverage output

Documentation structure:
```
docs/
├── api/                  # OpenAPI schema (YAML)
├── architecture/         # Architecture diagrams
├── benchmarks/           # Performance benchmark data and evidence
│   ├── benchmark-results.csv
│   └── screenshots/
│       ├── before/        # Pre-optimization screenshots and EXPLAIN output
│       └── after/         # Post-optimization screenshots and EXPLAIN output
├── postman/              # Postman collection
├── screenshots/          # Application screenshots
├── testing/              # Testing screenshots (unit, API, integration, coverage)
└── testing_reports/      # Text-based pytest and coverage reports
```

---

## 🗂️ Documentation Assets

| Asset | Location |
|-------|----------|
| Swagger UI | `/api/v1/docs/` |
| ReDoc | `/api/v1/docs/redoc/` |
| OpenAPI Schema | `/api/v1/schema/` |
| OpenAPI YAML | `docs/api/openapi.yaml` |
| Architecture | `docs/architecture/` |
| Screenshots | `docs/screenshots/` |
| Postman Collection | `docs/postman/` |
| Testing Screenshots | `docs/testing/` |
| Testing Reports | `docs/testing_reports/` |
| Benchmark Results CSV | `docs/benchmarks/benchmark-results.csv` |
| Benchmark Screenshots (Before) | `docs/benchmarks/screenshots/before/` |
| Benchmark Screenshots (After) | `docs/benchmarks/screenshots/after/` |
| Docker Compose (Dev) | `docker-compose.dev.yml` |
| Docker Compose (Prod) | `docker-compose.prod.yml` |
| Caddy Configuration | `Caddyfile` |
| Gunicorn Configuration | `gunicorn.conf.py` |

---

## 🐳 Docker Support

AI Ops can run entirely using Docker Compose — no local Python, PostgreSQL, or Redis installation required.

### Containers

The development stack (`docker-compose.dev.yml`) runs five services, while the production stack (`docker-compose.prod.yml`) adds **Caddy** as a sixth service for reverse proxying and HTTPS:

| Service | Container | Image | Purpose |
|---------|-----------|-------|---------|
| `web` | `ai_ops_web` | Custom (`Dockerfile`) | Django development server / Gunicorn via `gunicorn.conf.py` (prod) |
| `db` | `ai_ops_db` | `postgres:16-alpine` | Main PostgreSQL database |
| `redis` | `ai_ops_redis` | `redis:7-alpine` | Celery broker and result backend (`--appendonly yes` in prod) |
| `celery` | `ai_ops_celery` | Custom (`Dockerfile`) | Background task processing |
| `celery-beat` | `ai_ops_celery_beat` | Custom (`Dockerfile`) | Periodic task scheduling |
| `caddy` | `ai_ops_caddy` | `caddy:2-alpine` | Reverse proxy and HTTPS (production stack) |

### Files

| File | Purpose |
|------|---------|
| `Dockerfile` | Production-grade image (`python:3.13-slim`, Gunicorn, build-time `collectstatic`, non-root `appuser`) |
| `gunicorn.conf.py` | Production Gunicorn WSGI configuration (`bind`, `WEB_CONCURRENCY` default `2`, timeouts, logging) |
| `docker-compose.dev.yml` | Development stack (`runserver`, hot-reload via `.:/app` volume mount, published dev ports) |
| `docker-compose.prod.yml` | Six-service production stack (Gunicorn, Caddy reverse proxy, internal network, no source mount) |
| `Caddyfile` | Caddy reverse proxy and HTTPS routing (`{$DOMAIN}`, `encode zstd gzip`, `reverse_proxy web:8000`) |
| `.dockerignore` | Excludes `.git`, `venv`, `.env*` (except `.env.example`), IDE files, and docs from build context |
| `.env.example` | Template for `.env.dev` and `.env.prod` |

### Quick Start (Development)

```bash
# Build and start all services
docker compose -f docker-compose.dev.yml up --build

# Start services (without rebuilding)
docker compose -f docker-compose.dev.yml up

# Stop all services
docker compose -f docker-compose.dev.yml down

# Stop and remove volumes (full reset — destroys database data)
docker compose -f docker-compose.dev.yml down -v
```

### Quick Start (Production)

```powershell
# Build and start all six production services
docker compose --env-file .env.prod -f docker-compose.prod.yml up --build -d

# Check service status
docker compose --env-file .env.prod -f docker-compose.prod.yml ps

# View logs
docker compose --env-file .env.prod -f docker-compose.prod.yml logs -f

# Apply database migrations
docker compose --env-file .env.prod -f docker-compose.prod.yml exec web python manage.py migrate --noinput

# Check for pending migrations
docker compose --env-file .env.prod -f docker-compose.prod.yml exec web python manage.py migrate --check

# Run Django deployment checks
docker compose --env-file .env.prod -f docker-compose.prod.yml exec web python manage.py check --deploy

# Stop all services (preserves persistent volumes)
docker compose --env-file .env.prod -f docker-compose.prod.yml down
```

> [!CAUTION]
> **Data Safety Warning:** Do **not** run `docker compose --env-file .env.prod -f docker-compose.prod.yml down -v` on the production stack unless you intentionally want to delete all associated persistent volumes (`postgres_data`, `redis_data`, `media_volume`, `caddy_data`, `caddy_config`) and destroy persistent database and application data.

> **Note:** The development compose file mounts the project directory as a volume (`.:/app`) for live code reloading and publishes `db` (`5432`), `redis` (`6379`), and `web` (`8000`) to the host. The production compose file does **not** mount source volumes — it uses the baked-in image. In production, PostgreSQL, Redis, and Django (`web:8000`) communicate exclusively over the internal `ai_ops_network` bridge and are not directly published to the host; only **Caddy** (`80` and `443`) faces the host/public network.

### Persistent Storage & Static Files

The production Compose configuration (`docker-compose.prod.yml`) defines five named volumes:

| Volume | Container Path | Purpose |
|--------|---------------|---------|
| `postgres_data` | `/var/lib/postgresql/data` | Persistent PostgreSQL database storage |
| `redis_data` | `/data` | Persistent Redis AOF data (`redis-server --appendonly yes`) |
| `media_volume` | `/app/media` | Application media uploads (directory owned by `appuser:appgroup`) |
| `caddy_data` | `/data` | Caddy persistent state and TLS certificates |
| `caddy_config` | `/config` | Caddy runtime configuration state |

- **Static Files (No `static_volume`):** Static assets are collected during the Docker image build (`python manage.py collectstatic --noinput` into `/app/staticfiles`) and served directly from the container image by **WhiteNoise** (`whitenoise.middleware.WhiteNoiseMiddleware` with `CompressedManifestStaticFilesStorage`).

### Caddy Reverse Proxy & Local HTTPS Verification

Production traffic enters through **Caddy** (`caddy:2-alpine`, container `ai_ops_caddy`) using `Caddyfile`:

```caddyfile
{$DOMAIN} {
    encode zstd gzip

    reverse_proxy web:8000
}
```

- **Routing & Compression:** Caddy terminates HTTPS, compresses responses (`zstd` and `gzip`), and proxies requests over `ai_ops_network` to the internal Django/Gunicorn container (`web:8000`).
- **Role of `DOMAIN`:** The `DOMAIN` environment variable controls the site address in `Caddyfile` (defaulting to `localhost` in `docker-compose.prod.yml` and `.env.example`).
- **Local vs. Public HTTPS:** In the local `.env.prod` configuration, `DOMAIN=localhost` was used to verify local HTTPS end-to-end (`https://localhost/api/v1/health/` returned HTTP `200`). This is a **local HTTPS verification** of the production Docker stack, **not** a completed public HTTPS deployment. Public HTTPS requires provisioning the target host, pointing a DNS hostname to its public IP, and updating `DOMAIN` accordingly.

### Docker Health Checks

Only `db`, `redis`, and `web` define container-level `healthcheck` probes in `docker-compose.prod.yml` (`caddy`, `celery`, and `celery-beat` do not configure container `healthcheck` blocks in `docker-compose.prod.yml`, and `celery` / `celery-beat` explicitly set `healthcheck: disable: true` in `docker-compose.dev.yml`):

| Container | Health Check | Interval |
|-----------|-------------|---------|
| PostgreSQL (`ai_ops_db`) | `pg_isready -U ${DB_USER:-postgres} -d ${DB_NAME:-ai_ops}` | 10s |
| Redis (`ai_ops_redis`) | `redis-cli ping` | 10s |
| Django (`ai_ops_web`) | `GET http://localhost:8000/api/v1/health/` with `X-Forwarded-Proto: https` (HTTP 200) | 30s |

- `web`, `celery`, and `celery-beat` wait for `db` and `redis` to report `service_healthy` before starting.
- `caddy` waits for `web` to report `service_healthy` before starting.
- Note that `docker-compose.prod.yml` passes `X-Forwarded-Proto: https` in the `web` container health check because `SECURE_SSL_REDIRECT = True` and `SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")` are active in `ai_ops/settings/prod.py`.

### Local Production Docker Stack Verification

The six-service production stack (`docker-compose.prod.yml`) was verified locally with the following observed results:

| Check | Observed Result |
|-------|----------------|
| Docker Compose services | All 6 running (`db`, `redis`, `web`, `caddy`, `celery`, `celery-beat`) |
| PostgreSQL (`ai_ops_db`) | Healthy |
| Redis (`ai_ops_redis`) | Healthy |
| Django web (`ai_ops_web`) | Healthy |
| Celery worker (`ai_ops_celery`) | Responding to `inspect().ping()` |
| Database migrations | No pending migrations (`migrate --check`) |
| Caddy local HTTPS | Working (`https://localhost/api/v1/health/`) |
| Health API | HTTP 200 (`status: healthy`, `celery_beat: unknown`) |
| Django deployment checks | `check --deploy` passes with 2 intentional HSTS warnings |

### Docker Features

- **Dockerfile** — Production-grade image with `python:3.13-slim`, Gunicorn (`gunicorn.conf.py`), non-root `appuser`, OCI labels, build-time `collectstatic`, and layer caching optimization
- **docker-compose.dev.yml** — Five-service development stack with hot reloading via volume mount
- **docker-compose.prod.yml** — Six-service production stack with Gunicorn, Caddy reverse proxy, persistent volumes (`postgres_data`, `redis_data`, `media_volume`, `caddy_data`, `caddy_config`), and restart policies
- **PostgreSQL** — `postgres:16-alpine` with persistent volume (`postgres_data`) and `pg_isready` health check
- **Redis** — `redis:7-alpine` with AOF persistence (`--appendonly yes`, `redis_data`) and `redis-cli ping` health check
- **Caddy** — `caddy:2-alpine` reverse proxy exposing ports `80` and `443` with `caddy_data` and `caddy_config` volumes
- **Celery Worker** — Asynchronous task processing with graceful shutdown (`stop_grace_period: 30s`)
- **Celery Beat** — Scheduled background tasks with `--schedule=/tmp/celerybeat-schedule` and graceful shutdown (`stop_grace_period: 30s`)
- **Health Checks** — HTTP-based health probes on Django via `/api/v1/health/` (exempted from auth, permissions, and throttling)
- **Non-root container** — Enhances security by running as `appuser`
- **Restart policies** — `unless-stopped` on all services
- **Environment variable support** — Configurable via `--env-file .env.dev` and `--env-file .env.prod`
- **Network isolation** — All services communicate over a dedicated `ai_ops_network` bridge; `db`, `redis`, and `web` are not published to the host in production

---

## ✨ Key Features

### 🚀 API & Infrastructure

- ✔ Dockerized deployment (development 5-service & production 6-service with Caddy)
- ✔ Railway cloud deployment (previous) & OCI self-hosted deployment (In Progress)
- ✔ Health monitoring endpoint
- ✔ Swagger / ReDoc / OpenAPI 3.0
- ✔ Postman Collection & Environment
- ✔ Celery asynchronous task processing
- ✔ Celery Beat periodic scheduling
- ✔ Redis broker & result backend
- ✔ PostgreSQL primary database
- ✔ Docker health checks (PostgreSQL, Redis, Django Web)
- ✔ Production Dockerfile (Gunicorn, non-root user)
- ✔ WhiteNoise static file serving
- ✔ Structured production logging
- ✔ MIT License

### 🔐 Authentication & Authorization

- **Custom User Model** — Email-based authentication (no username field)
- **JWT Authentication** — Access tokens (15 min) and refresh tokens (7 days) via SimpleJWT
- **Session-Based Token Management** — Each login creates a DB-tracked session with hashed refresh tokens
- **Google OAuth 2.0 Login** — Full Google Sign-In flow with token verification, automatic user provisioning, and internal JWT issuance
- **Email Verification** — Mandatory email verification with secure hashed tokens (24-hour expiry)
- **Password Reset** — Token-based password reset with hashed tokens (30-minute expiry), invalidates all sessions on reset
- **Logout** — Soft session deactivation preserving audit history

### 📊 Monitoring

- **Log Ingestion API** — Create, list, and retrieve structured monitoring log entries
- **Service Model** — Track registered services with status (`active`, `down`, `maintenance`), slug generation, and soft delete
- **Structured Log Data** — Status, severity, HTTP status code, response time (ms), message, and JSON metadata per log entry
- **Cursor Pagination** — Efficient cursor-based pagination for time-series log data
- **Advanced Filtering** — Filter by service, status, status code, time range, response time range, and message text
- **Ordering** — Sort by `created_at` or `response_time_ms`

### 🚨 Alert Engine

- **Automated Alert Generation** — Logs are evaluated against alert rules via Celery background tasks
- **Error Detection** — Triggers on error status or HTTP 5xx status codes
- **High Latency Detection** — Triggers when response time exceeds 1000ms threshold
- **Severity Classification** — Automatic severity assignment (`low`, `medium`, `high`, `critical`) based on status code and latency buckets
- **Alert Deduplication** — Unique constraint per service + type + alert key prevents duplicate active alerts
- **Cooldown Window** — 30-second cooldown prevents alert flooding
- **Trigger Count Tracking** — Atomic counter increments on repeated alert triggers
- **Race Condition Recovery** — IntegrityError fallback with row-level locking (`SELECT FOR UPDATE`)
- **Alert Lifecycle** — `open` → `acknowledged` → `resolved` workflow with resolution notes
- **Immutable Incident Records** — Alerts are treated as append-only; no generic update/delete operations

### 📨 Notification System

The notification system follows a clean, layered architecture:

```
Alert Created/Updated
        ↓
  Celery Task (dispatch_alert_notifications_task)
        ↓
  Notification Service (orchestrator)
        ↓
  Email Service (provider)
        ↓
  Resend API (delivery)
```

- **Asynchronous Notifications** — Alert notifications are dispatched asynchronously via Celery background tasks
- **Notification Service Layer** — Provider-isolated orchestration with per-provider error handling; provider failures never interrupt alert processing
- **Resend Email Delivery** — Production email delivery powered by the Resend API (`resend` Python SDK)
- **HTML Email Templates** — Professional HTML template (`alert_created.html`) and plain-text fallback (`alert_created.txt`) for alert notifications
- **Feature Flags** — `EMAIL_NOTIFICATIONS_ENABLED` and `SLACK_NOTIFICATIONS_ENABLED` toggle notification channels independently
- **Slack Placeholder** — Structured placeholder ready for Slack Incoming Webhooks integration
- **Transaction Safety** — Notification tasks are dispatched via `transaction.on_commit()` to ensure alerts exist in the database before workers process them

#### Notification Screenshots

**Email Verification Notification**

![Email Verification Notification](docs/screenshots/email-verification-notification.png)

**High Latency Alert Notification**

![High Latency Alert Notification](docs/screenshots/high-latency-alert-notification.png)

**Critical Error Alert Notification**

![Critical Error Alert Notification](docs/screenshots/critical-error-alert-notification.png)

### 🧹 Cleanup Services

- **Accounts Cleanup** — Hourly scheduled task: expired email verification tokens, expired password reset tokens, inactive sessions (90-day retention)
- **Monitoring Cleanup** — Daily scheduled task (3 AM): monitoring logs older than 120 days
- **Alerts Cleanup** — Daily scheduled task (4 AM): resolved alerts older than 90 days

### 🏥 Health Monitoring

- **Health Check Endpoint** — `GET /api/v1/health/` (`HealthCheckAPIView` in `monitoring/views.py`, delegating to `monitoring/services/health_service.py`)
- **Subsystem Status Reporting:**
  - **Application (`healthy`):** Verifies the Django process is alive.
  - **Database (`healthy`):** Executes `SELECT 1` against PostgreSQL via Django's default connection.
  - **Redis (`healthy`):** Direct `PING` against `CELERY_BROKER_URL` using `redis-py`.
  - **Celery (`healthy`):** Broker connectivity test + worker discovery via `celery_app.control.inspect(timeout=2.0).ping()`.
  - **Celery Beat (`unknown`):** Returns `{"status": "unknown", "info": "Direct verification not yet implemented."}` — independent Beat health monitoring is not yet implemented, and `unknown` does not degrade overall health. Distinguish carefully between Celery worker ping verification, Beat container startup/scheduling (`celery -A ai_ops beat -l info --schedule=/tmp/celerybeat-schedule`), and independent Beat health verification.
- **Metadata** — Environment, API version, Django version, hostname, UTC timestamp, uptime, response time (`Cache-Control: no-store`).
- **Orchestrator Probe Exemption (`87093df`):** `HealthCheckAPIView` sets `authentication_classes = []`, `permission_classes = []`, and `throttle_classes = []`. Previously, periodic Docker health probes consumed the global DRF `AnonRateThrottle` (`100/day`) allowance and eventually received HTTP `429`, marking `ai_ops_web` unhealthy despite healthy subsystems. Exempting the health view keeps probes returning HTTP `200` (or `503` if degraded) while all other API endpoints retain their configured throttling. Verified with 64 passing monitoring view tests, Django system checks, rebuilt Docker web image, healthy `ai_ops_web` container, and HTTP `200` via `https://localhost/api/v1/health/`.

### 📦 Static File Serving

- **WhiteNoise** — Production static file serving via `whitenoise.middleware.WhiteNoiseMiddleware`
- **Compressed Manifests** — `CompressedManifestStaticFilesStorage` for cache-busting and Gzip/Brotli compression
- **Build-Time Collection** — `collectstatic` runs during Docker image build so the container is ready to serve static files immediately on startup

### 📋 Structured Logging

AI Ops uses Django's structured logging framework with a standardized format:

```
[2026-07-20 10:30:00] INFO monitoring: Starting alert processing for log 42
```

| Logger | Level | Propagate | Purpose |
|--------|-------|-----------|---------|
| `root` | INFO | — | Catch-all |
| `django` | INFO | No | Django framework logs |
| `ai_ops` | INFO | No | Application-wide logs |
| `monitoring` | INFO | No | Log ingestion and alert engine |
| `alerts` | INFO | No | Alert lifecycle and notifications |

**What Gets Logged:**

- User registration, login, logout, email verification
- Alert rule evaluation (matching rules, cooldown skips, create/update decisions)
- Notification dispatch (email sent/failed via Resend, Slack placeholder)
- Cleanup task execution (deleted token / session / log / alert counts)
- Race condition recovery (IntegrityError fallbacks)
- Celery task start/finish with log and alert IDs

### 🐳 Dockerized Environment

- **Dockerfile** — Production-grade image with `python:3.13-slim`, Gunicorn (`gunicorn.conf.py`), non-root `appuser`, build-time `collectstatic`, layer caching
- **Docker Compose (Dev)** — Five-service development stack (`docker-compose.dev.yml`) with hot-reload via volume mount
- **Docker Compose (Prod)** — Six-service production stack (`docker-compose.prod.yml`) with Gunicorn, Caddy reverse proxy, persistent volumes, and baked-in image
- **PostgreSQL Container** — `postgres:16-alpine` with persistent volume (`postgres_data`) and `pg_isready` health check
- **Redis Container** — `redis:7-alpine` with AOF persistence (`redis_data`) and `redis-cli ping` health check
- **Caddy Container** — `caddy:2-alpine` reverse proxy and HTTPS termination (`caddy_data`, `caddy_config`)
- **Celery Worker Container** — Async task processing with graceful shutdown (`stop_grace_period: 30s`)
- **Celery Beat Container** — Periodic task scheduling (`--schedule=/tmp/celerybeat-schedule`) with graceful shutdown (`stop_grace_period: 30s`)
- **Docker Health Checks** — HTTP-based health probes on the Django container via `/api/v1/health/` (with `X-Forwarded-Proto: https`)

---

## 🏗️ Architecture

### Overall Architecture

![Overall Architecture](docs/architecture/architecture.png)

### Database Schema

![Database Schema](docs/architecture/database-schema.png)

### Request Flow Diagram

![Request Flow](docs/architecture/request-flow.png)

### Request Flow

```
HTTP Request
    │
    ▼
┌────────────────┐
│   Django URL    │ ─── URL routing (/api/v1/...)
│   Router       │
└────────┬───────┘
         │
         ▼
┌────────────────┐
│   Views /      │ ─── Request validation, permission checks
│   ViewSets     │
└────────┬───────┘
         │
         ▼
┌────────────────┐
│  Serializers   │ ─── Input validation, output formatting
└────────┬───────┘
         │
         ▼
┌────────────────┐
│  Service Layer │ ─── Business logic, orchestration
└────────┬───────┘
         │
    ┌────┴─────────────────────┐
    ▼                          ▼
┌────────┐         ┌─────────────────────┐
│ Models │         │  transaction.on_commit()
│  (DB)  │         │         │
└────────┘         │         ▼
                   │  ┌──────────────┐
                   │  │ Celery Task  │ ─── Async alert processing,
                   │  └──────┬───────┘     notification dispatch,
                   │         │             cleanup jobs
                   │         ▼
                   │  ┌──────────────┐
                   │  │    Redis     │ ─── Broker + Result Backend
                   │  │   (Broker)   │
                   │  └──────┬───────┘
                   │         │
                   │         ▼
                   │  ┌──────────────┐
                   │  │Celery Worker │
                   │  └──────┬───────┘
                   │         │
                   │         ▼
                   │  ┌───────────────────┐
                   │  │ Notification Svc  │
                   │  │        ↓          │
                   │  │  Email Service    │
                   │  │        ↓          │
                   │  │  Resend API       │
                   │  └───────────────────┘
                   └─────────────────────┘

Celery Beat ──→ Redis ──→ Celery Worker ──→ Scheduled Cleanup Tasks
```

### Component Responsibilities

| Component | Responsibility |
|-----------|---------------|
| **Views / ViewSets** | HTTP handling, permission enforcement, schema decoration |
| **Serializers** | Input validation, read/write separation, response formatting |
| **Services** | Business logic, DB transactions, token management, orchestration |
| **Models** | Data persistence, constraints, indexes, domain methods |
| **Tasks** | Async processing, retry policies, Celery Beat scheduling |
| **Notification Service** | Provider-isolated notification orchestration |
| **Email Service** | Email delivery via Resend API |
| **Schemas** | OpenAPI documentation decorators with examples |
| **Filters** | `django-filter` backends for query parameter filtering |
| **Pagination** | Cursor-based pagination for time-series data |
| **Throttling** | IP-based rate limiting per endpoint |

---

## ☁️ Deployment

### Previous Deployment — Railway

AI Ops was previously deployed to **Railway** as a multi-service application (Live URL preserved under [Live Deployment](#-live-deployment-previous-deployment--railway)):

| Service | Runtime | Description |
|---------|---------|-------------|
| **Django Web** | Gunicorn | WSGI server binding to `$PORT`, workers configurable via `WEB_CONCURRENCY` |
| **PostgreSQL** | Managed | Railway-provisioned PostgreSQL instance (backup policy managed externally in Railway; not configured in repository) |
| **Redis** | Managed | Message broker and result backend, accessible via Railway's internal private network |
| **Celery Worker** | `celery -A ai_ops worker` | Processes async tasks — alert evaluation, notification dispatch |
| **Celery Beat** | `celery -A ai_ops beat` | Schedules periodic cleanup tasks (accounts, logs, alerts) |

**Infrastructure Details:**

- **Gunicorn** — Production WSGI server with configurable worker count (`WEB_CONCURRENCY`), binds to `$PORT`
- **PostgreSQL** — Managed Railway instance; connection via `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` environment variables
- **Redis** — Internal private networking between Django, Celery Worker, and Celery Beat; configured via `CELERY_BROKER_URL` and `CELERY_RESULT_BACKEND`
- **Celery Worker** — Async task processing with exponential backoff retries (max 5) on alert evaluation and notification dispatch, soft time limit 300s, hard time limit 600s
- **Celery Beat** — Periodic scheduler for accounts cleanup (hourly), log retention (daily 3 AM), alert retention (daily 4 AM)
- **WhiteNoise** — `CompressedManifestStaticFilesStorage` serves static files with Gzip/Brotli compression and cache-busting hashes; `collectstatic` runs at Docker build time
- **Resend** — Production email delivery via the `resend` Python SDK; no SMTP server required
- **Health Checks** — Railway monitors the Django service via `GET /api/v1/health/` (unauthenticated)
- **Environment Variables** — All secrets and configuration managed via Railway's environment variable interface

---

### Current Deployment — Oracle Cloud Infrastructure (OCI)

> **Status: In Progress** — Local production Docker stack verified (`https://localhost/api/v1/health/` returning HTTP `200`); public OCI VM deployment and public HTTPS cutover are **not yet completed**.

The current deployment target is a self-hosted **Oracle Cloud Infrastructure (OCI)** Virtual Machine running the six-service production stack defined in `docker-compose.prod.yml`.

#### 1. Deployment Architecture

All six services run inside a dedicated Docker bridge network (`ai_ops_network`), with only **Caddy** exposing public ports:

| Service | Container | Image / Build | Responsibility |
|---------|-----------|---------------|----------------|
| `web` | `ai_ops_web` | Custom (`Dockerfile`) | Django + Gunicorn WSGI server (`gunicorn.conf.py`, port `8000` internal only) |
| `db` | `ai_ops_db` | `postgres:16-alpine` | Primary PostgreSQL database (`postgres_data` volume, internal only) |
| `redis` | `ai_ops_redis` | `redis:7-alpine` | Celery broker & result backend with AOF persistence (`redis_data` volume, internal only) |
| `celery` | `ai_ops_celery` | Custom (`Dockerfile`) | Async worker for alert evaluation and email notification dispatch |
| `celery-beat` | `ai_ops_celery_beat` | Custom (`Dockerfile`) | Periodic task scheduler (`--schedule=/tmp/celerybeat-schedule`) |
| `caddy` | `ai_ops_caddy` | `caddy:2-alpine` | Public reverse proxy, compression (`zstd`, `gzip`), and HTTPS termination (`80`, `443`) |

#### 2. OCI VM Provisioning *(Planned — Not Yet Completed)*

- **Completed locally:** Production `Dockerfile`, `gunicorn.conf.py`, `Caddyfile`, `.env.example`, and `docker-compose.prod.yml` verified locally with `DOMAIN=localhost`.
- **Pending on OCI:** Provision an OCI Compute VM (e.g., Ubuntu LTS), attach a public IP address, and configure OCI Security Lists / Network Security Groups.

#### 3. SSH Access *(Planned — Not Yet Completed)*

Once the OCI VM is provisioned with a public IP and SSH key pair, connect using your OCI user and private key:

```bash
ssh -i /path/to/private-key <oci-ssh-user>@<oci-public-ip>
```

#### 4. Firewall and Network Configuration *(Planned on OCI / Verified in Compose)*

- **Public-facing ingress (OCI Security List & VM host firewall):** Allow TCP `22` (SSH, restrict to trusted IP), TCP `80` (HTTP, ACME/redirect), and TCP `443` (HTTPS via Caddy).
- **Internal Docker isolation (verified in `docker-compose.prod.yml`):** `db` (`5432`), `redis` (`6379`), and `web` (`8000`) do **not** declare host `ports:` mappings in `docker-compose.prod.yml`; they are reachable only within `ai_ops_network`.

#### 5. Docker Installation *(Planned — Not Yet Completed on OCI)*

On an Ubuntu OCI VM, install Docker Engine and the Docker Compose plugin before deploying (not yet executed on an OCI host):

```bash
# Install Docker Engine and Docker Compose plugin (run on target Ubuntu VM)
sudo apt-get update
sudo apt-get install -y ca-certificates curl
# Follow Docker's official repository setup, then install:
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo usermod -aG docker $USER
```

#### 6. Environment Configuration

Create `.env.prod` on the host from `.env.example` (never commit `.env.prod` to Git; `.gitignore` and `.dockerignore` exclude `.env.*`). Required variable groups and purposes:

- **Django Core:** `SECRET_KEY`, `DEBUG` (`False`), `DJANGO_SETTINGS_MODULE` (`ai_ops.settings.prod`), `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`
- **Database:** `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` (`db`), `DB_PORT` (`5432`)
- **Celery & Redis:** `CELERY_BROKER_URL` (`redis://redis:6379/0`), `CELERY_RESULT_BACKEND` (`redis://redis:6379/0`)
- **Email & Notifications:** `EMAIL_PROVIDER` (`resend`), `RESEND_API_KEY`, `DEFAULT_FROM_EMAIL`, `ALERT_EMAIL_RECIPIENTS`, `EMAIL_NOTIFICATIONS_ENABLED`, `SLACK_NOTIFICATIONS_ENABLED`
- **OAuth & URLs:** `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `FRONTEND_URL`, `BACKEND_URL`
- **Caddy & Gunicorn:** `DOMAIN` (Caddy site address — `localhost` locally, public DNS hostname on OCI), `WEB_CONCURRENCY` (default `2`), `PORT` (default `8000`)

#### 7. Production Docker Compose Deployment

Always pass `--env-file .env.prod` so Compose variable interpolation (such as `DB_NAME`, `DB_USER`, `DB_PASSWORD`, and `DOMAIN`) resolves consistently alongside `env_file: .env.prod`:

```powershell
# Validate resolved Compose configuration
docker compose --env-file .env.prod -f docker-compose.prod.yml config --quiet

# Build and start all six services
docker compose --env-file .env.prod -f docker-compose.prod.yml up --build -d

# Stop services (preserves volumes)
docker compose --env-file .env.prod -f docker-compose.prod.yml down
```

> [!CAUTION]
> **Never run `docker compose --env-file .env.prod -f docker-compose.prod.yml down -v` in production** unless intentionally wiping `postgres_data`, `redis_data`, `media_volume`, `caddy_data`, and `caddy_config`.

#### 8. Database and Redis Persistence

- **PostgreSQL (`postgres_data`):** Mounted at `/var/lib/postgresql/data`; reached internally by Django and Celery via `DB_HOST=db` (`postgres:16-alpine`).
- **Redis (`redis_data`):** Mounted at `/data` with `redis-server --appendonly yes` enabled; reached internally via `redis://redis:6379/0`.
- **Caddy (`caddy_data`, `caddy_config`) & Media (`media_volume`):** Persist TLS certificate state, Caddy config, and `/app/media`.

#### 9. Caddy and Public HTTPS *(Pending Public Domain Cutover)*

- `Caddyfile` binds `{$DOMAIN}` and proxies traffic with `encode zstd gzip` to `reverse_proxy web:8000`.
- **Future public HTTPS step:** After the OCI VM receives its public IP, configure a free DNS hostname (such as **DuckDNS** or **No-IP**) pointing to that public IP, update `DOMAIN`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, and `BACKEND_URL` in `.env.prod`, and restart Caddy so it can issue public TLS certificates automatically.

#### 10. Migrations and Static/Media Files

- **Database migrations:** Run explicitly against the `web` container after startup:
  ```powershell
  docker compose --env-file .env.prod -f docker-compose.prod.yml exec web python manage.py migrate --noinput
  docker compose --env-file .env.prod -f docker-compose.prod.yml exec web python manage.py migrate --check
  ```
- **Static files:** Collected into `/app/staticfiles` during `docker build` (`python manage.py collectstatic --noinput`) and served by WhiteNoise (`CompressedManifestStaticFilesStorage`); there is no separate `static_volume`.
- **Media files:** Stored in the named `media_volume` mounted at `/app/media` (owned by `appuser:appgroup`).

#### 11. Production Smoke Tests

```powershell
# Confirm all 6 containers are running and inspect health status where configured
docker compose --env-file .env.prod -f docker-compose.prod.yml ps

# Inspect logs for errors
docker compose --env-file .env.prod -f docker-compose.prod.yml logs -f

# Run Django deployment security checks (expects 2 intentional HSTS warnings)
docker compose --env-file .env.prod -f docker-compose.prod.yml exec web python manage.py check --deploy
```

- Verify the health endpoint (`https://localhost/api/v1/health/` locally; `https://<DOMAIN>/api/v1/health/` once OCI public DNS is live) returns HTTP `200` with `application`, `database`, `redis`, and `celery` reporting `healthy` (and `celery_beat` reporting `unknown`).

#### 12. Backup and Recovery *(Pending Operational Task)*

- **Status:** Pending — no automated backup script, scheduled `pg_dump` job, or tested restore procedure currently exists in this repository. Implementing and testing periodic `postgres_data` backups (`pg_dump`) and restore verification remains a pre-cutover operational task for OCI.

### Docker Compose

For self-hosted deployments, use the provided Docker Compose configurations:

- **Development** — `docker-compose.dev.yml` (5 services: Django `runserver`, hot-reload, volume mount)
- **Production** — `docker-compose.prod.yml` (6 services: Gunicorn, Caddy reverse proxy, persistent `postgres_data`/`redis_data`/`media_volume`/`caddy_data`/`caddy_config` volumes, restart policies)

---

## 🏆 Production Highlights

- **Gunicorn** WSGI server with configurable concurrency (`WEB_CONCURRENCY`)
- **WhiteNoise** compressed static file serving with cache-busting manifests
- **Celery + Redis** for async task processing and periodic scheduling
- **Resend API** for transactional email delivery — no SMTP dependency
- **`transaction.on_commit()`** ensures Celery tasks execute only after successful DB commits
- **Split settings** (`dev.py` / `prod.py`) with `django-environ` for secret management
- **Security hardening** — SSL redirect, 1-year HSTS (subdomain/preload deferred until public domain verification), secure cookies, CSRF protection, non-root container
- **Health check endpoint** for Docker, Railway, and load balancer probes
- **Alert deduplication** with cooldown windows and row-level locking
- **Retry strategy** with exponential backoff on alert evaluation and notification tasks (`process_log_for_alerts_task` enables `retry_backoff=True` and `retry_jitter=True`; `dispatch_alert_notifications_task` enables `retry_backoff=True`; cleanup tasks do not configure retries)

---

## 🛠️ Tech Stack

### Backend

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | `3.13.13` (local `venv`) / `python:3.13-slim` (Docker image) | Runtime |
| Django | 5.2.1 | Web framework |
| Django REST Framework | 3.16.0 | REST API |
| PostgreSQL | 16 (`postgres:16-alpine`) | Primary database |
| Redis | 7 (`redis:7-alpine`) | Celery broker & result backend (`redis` Python client `8.0.1`) |
| Celery (Worker & Beat) | 5.6.3 | Async task processing and built-in Beat scheduler (`celery -A ai_ops beat`) |
| `django-celery-beat` | 2.9.0 | Django Celery Beat extension package (in `INSTALLED_APPS`; schedules currently defined via `CELERY_BEAT_SCHEDULE` in `base.py`) |
| Gunicorn | 26.0.0 | Production WSGI server |

### Authentication

| Technology | Version | Purpose |
|------------|---------|---------|
| SimpleJWT | 5.5.1 | JWT authentication |
| django-allauth | 65.18.0 | Google OAuth 2.0 |
| google-auth | 2.56.0 | Google ID token verification |
| PyJWT | 2.13.0 | JWT token handling |

### Email & Notifications

| Technology | Version | Purpose |
|------------|---------|---------|
| Resend | 2.34.0 | Production email delivery API |
| django-anymail | 15.0 | Email provider abstraction layer |

### Containerization & Deployment

| Technology | Purpose |
|------------|---------|
| Docker | Production-grade container image (`python:3.13-slim`) |
| Docker Compose | Multi-service orchestration (5-service dev & 6-service prod) |
| Caddy | Reverse proxy and HTTPS termination (`caddy:2-alpine`) |
| Railway | Previous cloud deployment platform |
| Oracle Cloud Infrastructure (OCI) | Target self-hosted VM deployment (**In Progress**) |
| WhiteNoise | Production static file serving (v6.12.0) |

### Documentation

| Technology | Version | Purpose |
|------------|---------|---------|
| drf-spectacular | 0.29.0 | OpenAPI 3.0 schema generation |
| Swagger UI | — | Interactive API explorer |
| ReDoc | — | Alternative API documentation viewer |

### Libraries & Utilities

| Technology | Version | Purpose |
|------------|---------|---------|
| django-filter | 25.1 | API filtering |
| django-ratelimit | 4.1.0 | Rate limiting |
| django-environ | 0.12.0 | Environment variable management |
| django-extensions | 4.1 | Development utilities |
| psycopg2-binary | 2.9.10 | PostgreSQL adapter |
| psutil | 7.2.2 | System resource monitoring for benchmarking |
| memory-profiler | 0.61.0 | Memory profiling for benchmarking |

### Testing

| Technology | Version | Purpose |
|------------|---------|---------|
| pytest | 9.1.1 | Test runner |
| pytest-django | 4.12.0 | Django integration for pytest |
| pytest-cov | 7.1.0 | Coverage plugin for pytest |
| factory_boy | 3.3.3 | Test data factories |
| Faker | 40.36.0 | Realistic fake data generation |
| coverage | 7.15.3 | Code coverage measurement |

---

## 📁 Project Structure

```
ai_ops/
├── ai_ops/                    # Django project configuration
│   ├── settings/
│   │   ├── base.py            # Shared settings (DB, JWT, Celery, logging, email, Resend, WhiteNoise)
│   │   ├── dev.py             # Development overrides (DEBUG, BrowsableAPI, AllowAny)
│   │   └── prod.py            # Production hardening (HSTS, secure cookies, SSL, ALLOWED_HOSTS)
│   ├── celery.py              # Celery application setup
│   ├── urls.py                # Root URL configuration with API versioning
│   ├── wsgi.py                # WSGI entry point
│   └── asgi.py                # ASGI entry point
│
├── accounts/                  # Authentication & user management app
│   ├── models.py              # User, EmailVerificationToken, PasswordResetToken, UserSession
│   ├── managers.py            # Custom UserManager (email-based)
│   ├── views.py               # Auth API views (register, login, verify, reset, Google)
│   ├── services.py            # Auth business logic (service classes)
│   ├── serializers.py         # Request/response serializers
│   ├── tokens.py              # JWT token generation and decoding
│   ├── utils.py               # Token generation, hashing, Resend email sending
│   ├── throttling.py          # Per-endpoint rate limiting
│   ├── tasks.py               # Celery cleanup tasks
│   ├── admin.py               # Custom UserAdmin
│   ├── schemas/
│   │   └── auth_schema.py     # OpenAPI schema decorators
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── 0002_emailverificationtoken_passwordresettoken_and_more.py
│   └── urls.py                # Auth URL routes
│
├── monitoring/                # Service monitoring, log ingestion & health checks
│   ├── models.py              # Service, Log models with indexes
│   ├── views.py               # LogViewSet (create, list, retrieve), HealthCheckAPIView
│   ├── serializers/
│   │   └── log_serializer.py  # LogWriteSerializer, LogReadSerializer
│   ├── services/
│   │   ├── alert_service.py   # Alert rule engine & alert processing
│   │   ├── benchmark_service.py # Reusable performance measurement infrastructure
│   │   ├── cleanup_service.py # Log retention cleanup
│   │   └── health_service.py  # Health check orchestrator (app, DB, Redis, Celery, Beat)
│   ├── management/
│   │   └── commands/
│   │       └── generate_logs.py # Bulk log generation for benchmarking
│   ├── filters.py             # Log filtering (status, service, time range, response time)
│   ├── pagination.py          # LogCursorPagination
│   ├── tasks.py               # Celery tasks (alert processing, log cleanup)
│   ├── admin.py               # ServiceAdmin, LogAdmin (read-only)
│   ├── schemas/
│   │   ├── log_schema.py      # OpenAPI schema decorators for logs
│   │   └── health_schema.py   # OpenAPI schema decorators for health check
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_log_idx_log_response_time.py   # Response-time ordering index
│   │   ├── 0003_enable_pg_trgm.py              # Enable pg_trgm extension
│   │   └── 0004_add_message_trigram_index.py    # GIN trigram index on message
│   └── urls.py                # Monitoring URL routes
│
├── alerts/                    # Alert management & notification app
│   ├── models.py              # Alert model with lifecycle, constraints, indexes
│   ├── views.py               # AlertViewSet (create, list, retrieve, resolve)
│   ├── serializers/
│   │   └── alert_serializer.py # AlertWrite, AlertRead, AlertResolve serializers
│   ├── services/
│   │   ├── notification_service.py  # Notification orchestrator (provider-isolated dispatch)
│   │   ├── email_service.py         # Resend email delivery
│   │   ├── slack_service.py         # Slack webhook placeholder
│   │   └── cleanup_service.py       # Resolved alert cleanup
│   ├── filters.py             # Alert filtering (status, type, severity, time, trigger count)
│   ├── pagination.py          # AlertCursorPagination
│   ├── tasks.py               # Celery tasks (notification dispatch, alert cleanup)
│   ├── admin.py               # AlertAdmin with bulk lifecycle actions
│   ├── schemas/
│   │   └── alert_schema.py    # OpenAPI schema decorators
│   ├── templates/emails/
│   │   ├── alert_created.html # HTML alert notification template
│   │   └── alert_created.txt  # Plain-text alert notification template
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── 0002_alert_resolution_note.py
│   └── urls.py                # Alert URL routes
│
├── tests/                     # Comprehensive test suite
│   ├── conftest.py            # Shared fixtures (user, service, log, alert, api_client)
│   ├── factories/             # factory_boy test data factories
│   │   ├── user_factory.py
│   │   ├── service_factory.py
│   │   ├── log_factory.py
│   │   ├── alert_factory.py
│   │   ├── token_factory.py
│   │   ├── session_factory.py
│   │   └── test_factories.py  # Factory self-tests
│   ├── accounts/              # Accounts unit tests
│   │   ├── test_models.py
│   │   ├── test_managers.py
│   │   ├── test_serializers.py
│   │   ├── test_services.py
│   │   ├── test_views.py
│   │   ├── test_tasks.py
│   │   ├── test_tokens.py
│   │   ├── test_urls.py
│   │   └── test_utils.py
│   ├── monitoring/            # Monitoring unit tests
│   │   ├── conftest.py
│   │   ├── test_models.py
│   │   ├── test_serializers.py
│   │   ├── test_views.py
│   │   ├── test_tasks.py
│   │   ├── test_filters.py
│   │   ├── test_pagination.py
│   │   ├── test_urls.py
│   │   ├── test_alert_service.py
│   │   ├── test_benchmark_service.py
│   │   ├── test_cleanup_service.py
│   │   ├── test_generate_logs_command.py
│   │   └── test_health_service.py
│   ├── alerts/                # Alerts unit tests
│   │   ├── test_models.py
│   │   ├── test_serializers.py
│   │   ├── test_views.py
│   │   ├── test_tasks.py
│   │   ├── test_filters.py
│   │   ├── test_pagination.py
│   │   ├── test_cleanup_service.py
│   │   ├── test_email_service.py
│   │   └── test_notification_service.py
│   ├── apis/                  # End-to-end API tests
│   │   ├── test_auth.py
│   │   ├── test_logs.py
│   │   ├── test_alerts.py
│   │   └── test_health.py
│   └── integration/           # Integration workflow tests
│       ├── test_login_workflow.py
│       ├── test_email_verification_workflow.py
│       ├── test_password_reset_workflow.py
│       ├── test_log_to_alert.py
│       ├── test_alert_notification.py
│       ├── test_monitoring_pipeline.py
│       ├── test_health_monitoring.py
│       └── test_permission_workflow.py
│
├── templates/
│   └── google_login_test/
│       └── google_test.html   # Google OAuth test page
│
├── docs/
│   ├── api/                   # OpenAPI schema (YAML)
│   ├── architecture/          # Architecture diagrams
│   ├── benchmarks/            # Performance benchmark data
│   │   ├── benchmark-results.csv
│   │   └── screenshots/
│   │       ├── before/        # Pre-optimization evidence
│   │       └── after/         # Post-optimization evidence
│   ├── postman/               # Postman collection
│   ├── screenshots/           # Application screenshots
│   ├── testing/               # Testing screenshots
│   └── testing_reports/       # Pytest & coverage text reports
│
├── Caddyfile                  # Caddy reverse proxy & HTTPS configuration
├── Dockerfile                 # Production-grade Docker image
├── gunicorn.conf.py           # Production Gunicorn WSGI configuration
├── docker-compose.dev.yml     # Development Docker Compose stack (5 services)
├── docker-compose.prod.yml    # Production Docker Compose stack (6 services)
├── .dockerignore              # Docker build context exclusions
├── manage.py                  # Django management script
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Python dependencies
├── .env.example               # Environment variable template
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Contribution guidelines
├── CHANGELOG.md               # Project changelog
└── .gitignore                 # Git ignore rules
```

---

## 🚀 Installation

### Prerequisites

- Python 3.13 (`3.13.13` verified in local `venv`; `python:3.13-slim` in `Dockerfile`)
- PostgreSQL 16 (`postgres:16-alpine` production image)
- Redis 7 (`redis:7-alpine` production image)

### Step 1 — Clone the Repository

```bash
git clone https://github.com/Him-Anshu26/ai-ops.git
cd ai-ops
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

**Activate the virtual environment:**

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure Environment Variables

```bash
cp .env.example .env.dev
```

Edit `.env.dev` with your local configuration (see [Environment Variables](#-environment-variables) below).

### Step 5 — Run Database Migrations

```bash
python manage.py migrate
```

### Step 6 — Create a Superuser

```bash
python manage.py createsuperuser
```

### Step 7 — Start Redis

```bash
# Docker
docker run -d -p 6379:6379 redis:latest

# Or use your local Redis installation
redis-server
```

### Step 8 — Start the Celery Worker

```bash
celery -A ai_ops worker --loglevel=info
```

### Step 9 — Start Celery Beat

```bash
celery -A ai_ops beat --loglevel=info
```

### Step 10 — Run the Development Server

```bash
python manage.py runserver
```

The API is now available at `http://localhost:8000/api/v1/`.

---

## 🔐 Environment Variables

All secrets and configuration are managed via `django-environ`. Variables are loaded from `.env.dev` (development) or `.env.prod` (production) based on the `DJANGO_SETTINGS_MODULE` setting.

> **Secret Handling & Version Control:** Both `.gitignore` and `.dockerignore` exclude `.env` and `.env.*` while keeping `!.env.example` tracked. Only `.env.example` is committed to Git — never commit `.env.dev` or `.env.prod`, never bake `.env` files into Docker images, and never print resolved secret values into documentation or logs. Locally, copy `.env.example` to `.env.dev` (or `.env.prod` for production-style Compose testing) and supply your own credentials.

### Core

| Variable | Required | Description | Default | Example |
|----------|:--------:|-------------|---------|---------|
| `SECRET_KEY` | ✅ | Django secret key | — | `your-secret-key` |
| `DEBUG` | ❌ | Enable debug mode | `False` | `True` |
| `ALLOWED_HOSTS` | ✅ (prod) | Comma-separated allowed hosts | — | `api.example.com` |
| `DJANGO_SETTINGS_MODULE` | ❌ | Settings module path | `ai_ops.settings.dev` | `ai_ops.settings.prod` |

### Database

| Variable | Required | Description | Default | Example |
|----------|:--------:|-------------|---------|---------|
| `DB_NAME` | ✅ | PostgreSQL database name | `postgres` | `ai_ops_db` |
| `DB_USER` | ✅ | PostgreSQL username | `postgres` | `postgres` |
| `DB_PASSWORD` | ✅ | PostgreSQL password | — | `your-db-password` |
| `DB_HOST` | ❌ | PostgreSQL host | `localhost` | `db` |
| `DB_PORT` | ❌ | PostgreSQL port | `5432` | `5432` |

### Celery & Redis

| Variable | Required | Description | Default | Example |
|----------|:--------:|-------------|---------|---------|
| `CELERY_BROKER_URL` | ✅ | Redis broker URL | — | `redis://localhost:6379/0` |
| `CELERY_RESULT_BACKEND` | ✅ | Redis result backend URL | — | `redis://localhost:6379/0` |

### Email (Resend)

| Variable | Required | Description | Default | Example |
|----------|:--------:|-------------|---------|---------|
| `EMAIL_PROVIDER` | ✅ | Email provider identifier | `console` | `resend` |
| `RESEND_API_KEY` | ✅ | Resend API key for email delivery | — | `re_xxxxxxxxx` |
| `DEFAULT_FROM_EMAIL` | ✅ | Default sender email address | — | `AI-Ops <onboarding@resend.dev>` |
| `ALERT_EMAIL_RECIPIENTS` | ✅ | Comma-separated alert recipients | — | `admin@example.com` |

### Notifications

| Variable | Required | Description | Default | Example |
|----------|:--------:|-------------|---------|---------|
| `EMAIL_NOTIFICATIONS_ENABLED` | ❌ | Enable email alert notifications | `True` | `True` |
| `SLACK_NOTIFICATIONS_ENABLED` | ❌ | Enable Slack notifications (placeholder) | `False` | `False` |

### OAuth & URLs

| Variable | Required | Description | Default | Example |
|----------|:--------:|-------------|---------|---------|
| `GOOGLE_CLIENT_ID` | ✅ | Google OAuth 2.0 client ID | — | `xxxx.apps.googleusercontent.com` |
| `GOOGLE_CLIENT_SECRET` | ✅ | Google OAuth 2.0 client secret | — | `GOCSPX-xxxx` |
| `FRONTEND_URL` | ❌ | Frontend base URL for email links | `http://localhost:3000` | `https://app.example.com` |
| `BACKEND_URL` | ❌ | Backend base URL | `http://localhost:8000` | `https://api.example.com` |

### Production

| Variable | Required | Description | Default | Example |
|----------|:--------:|-------------|---------|---------|
| `DOMAIN` | ✅ (prod/Caddy) | Caddy site address (`localhost` locally; public hostname on OCI) | `localhost` | `your-hostname.example` |
| `CSRF_TRUSTED_ORIGINS` | ✅ (prod) | Comma-separated trusted origins for CSRF | `https://localhost` | `https://your-domain.com` |
| `WEB_CONCURRENCY` | ❌ | Gunicorn worker count (`Dockerfile` / `gunicorn.conf.py`) | `2` | `2` |
| `PORT` | ❌ | Port Gunicorn binds to | `8000` | `8000` |

---

## 📮 Postman

You can quickly test the API by importing the provided Postman collection.

- **Collection**: `docs/postman/AI_Ops.postman_collection.json` (Contains every endpoint)

Users only need to change the Base URL and update Tokens in the environment variables.

---

## 📸 Screenshots

### Swagger API Documentation
![Swagger Home](docs/screenshots/swagger-home.png)
*Interactive API documentation powered by drf-spectacular.*

### User Registration
![Registration API](docs/screenshots/register-user.png)
*Endpoint for registering new users with validation.*

### User Login
![Login API](docs/screenshots/login-api.png)
*JWT-based authentication endpoint.*

### Health Check
![Health API](docs/screenshots/health-api.png)
*System health monitoring endpoint.*

### Docker Infrastructure
![Docker Containers](docs/screenshots/docker-containers.png)
*Containerized services running via Docker Compose.*

### Historical Test Run
![Historical test run screenshot](docs/testing/all_tests_passed.png)
*Screenshot from a historical full-suite run; see [Current Verification Status](#current-verification-status) for the latest confirmed test results.*

### Code Coverage Report
![Coverage Report](docs/testing/coverage_report_06.png)
*Code coverage summary across all application modules.*

---

## 📡 API Documentation

The project provides comprehensive API documentation out of the box using:
- **OpenAPI 3**
- **Swagger UI**
- **ReDoc**

### Interactive Documentation

| URL | Interface | Live Link |
|-----|-----------|----------|
| `/api/v1/docs/` | Swagger UI | [Open Swagger](https://ai-ops-production-himanshu26.up.railway.app/api/v1/docs/) |
| `/api/v1/docs/redoc/` | ReDoc | [Open ReDoc](https://ai-ops-production-himanshu26.up.railway.app/api/v1/docs/redoc/) |
| `/api/v1/schema/` | Raw OpenAPI 3.0 JSON schema | [Download Schema](https://ai-ops-production-himanshu26.up.railway.app/api/v1/schema/) |

### API Endpoints

#### Authentication — `/api/v1/accounts/`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/register/` | Register new user account |
| `POST` | `/login/` | Authenticate and receive JWT tokens |
| `GET` | `/verify-email/?token=<token>` | Verify email address |
| `POST` | `/resend-verification/` | Resend verification email |
| `POST` | `/refresh/` | Refresh access token |
| `POST` | `/logout/` | Invalidate current session |
| `POST` | `/password-reset/` | Request password reset email |
| `POST` | `/password-reset-confirm/` | Reset password with token |
| `POST` | `/google-login/` | Authenticate via Google ID token |
| `GET` | `/google-test/` | Google OAuth test page (full path: `/api/v1/accounts/google-test/`; excluded from OpenAPI schema) |

#### Monitoring — `/api/v1/monitoring/`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/logs/` | List monitoring logs (paginated, filterable) |
| `POST` | `/logs/` | Create a new monitoring log entry |
| `GET` | `/logs/{id}/` | Retrieve a single log entry |

#### Alerts — `/api/v1/alerts/`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | List alerts (paginated, filterable) |
| `POST` | `/` | Create an alert (testing/QA) |
| `GET` | `/{id}/` | Retrieve a single alert |
| `POST` | `/{id}/resolve/` | Resolve an alert with resolution note |

#### Health — `/api/v1/health/`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | System health check (unauthenticated) |

#### Documentation — `/api/v1/`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/docs/` | Swagger UI interactive explorer |
| `GET` | `/docs/redoc/` | ReDoc API documentation |
| `GET` | `/schema/` | Raw OpenAPI 3.0 JSON schema |

---

## 🔑 Authentication Flow

### Registration & Email Verification

```
1. POST /api/v1/accounts/register/
   → User created (is_verified=False)
   → Raw token generated (secrets.token_urlsafe)
   → Token SHA-256 hashed before DB storage
   → Verification email sent via Resend API with raw token link
   → Token expires in 24 hours

2. GET /api/v1/accounts/verify-email/?token=<raw_token>
   → Incoming token hashed with SHA-256
   → Hash compared against DB record
   → User marked is_verified=True
   → Token deleted (one-time use)
```

### Login & JWT Lifecycle

```
3. POST /api/v1/accounts/login/
   → Credentials validated (email + password)
   → Email verification enforced
   → Unique session_id generated
   → Access token generated (15 min, contains user_id + session_id)
   → Refresh token generated (7 days, contains user_id + session_id)
   → Refresh token SHA-256 hashed and stored in UserSession
   → Both tokens returned to client

4. POST /api/v1/accounts/refresh/
   → Refresh token JWT decoded and validated
   → Active session lookup by user_id + session_id
   → Incoming refresh token hash compared against DB hash
   → New access token issued (same session_id)

5. POST /api/v1/accounts/logout/
   → session_id extracted from JWT payload
   → UserSession marked is_active=False (soft logout)
   → Session preserved for audit history
```

### Password Reset

```
6. POST /api/v1/accounts/password-reset/
   → Generic response regardless of email existence
   → Reset token generated and hashed (30 min expiry)
   → Reset email sent via Resend API with raw token link

7. POST /api/v1/accounts/password-reset-confirm/
   → Token validated and expiry checked
   → Password updated (hashed)
   → ALL user sessions invalidated
   → Token deleted (one-time use)
```

### Google OAuth 2.0

```
8. POST /api/v1/accounts/google-login/
   → Google ID token verified via google.oauth2.id_token
   → Issuer validated (accounts.google.com)
   → Email verification status checked
   → Existing user found or new user auto-provisioned
   → SocialAccount record created/linked
   → Internal session created with JWT tokens
   → Standard access + refresh tokens returned
```

---

## ⚙️ Background Processing

### Celery Configuration

| Setting | Value |
|---------|-------|
| Broker | Redis |
| Result Backend | Redis |
| Serializer | JSON |
| Soft Time Limit | 300 seconds |
| Hard Time Limit | 600 seconds |
| Broker Connection Retry | On startup |

Alert processing occurs **after successful database commit** via `transaction.on_commit()`, preventing race conditions where Celery workers execute before the transaction is committed.

### Asynchronous Tasks

| Task | App | Trigger | Description |
|------|-----|---------|-------------|
| `process_log_for_alerts_task` | monitoring | On log creation (`transaction.on_commit`) | Evaluates alert rules against new log |
| `dispatch_alert_notifications_task` | alerts | On alert creation/update (`transaction.on_commit`) | Dispatches email notifications via Resend |
| `cleanup_accounts` | accounts | Celery Beat — every hour | Cleans expired tokens and inactive sessions |
| `cleanup_monitoring` | monitoring | Celery Beat — daily at 3:00 AM | Deletes logs older than 120 days |
| `cleanup_alerts_task` | alerts | Celery Beat — daily at 4:00 AM | Deletes resolved alerts older than 90 days |

### Retry Strategy

The `process_log_for_alerts_task` and `dispatch_alert_notifications_task` implement production-grade retry policies:

- **Auto-retry on** — `ConnectionError` (`process_log_for_alerts_task`); `DatabaseError`, `ConnectionError` (`dispatch_alert_notifications_task`)
- **Max retries** — 5
- **Backoff** — Exponential (`retry_backoff=True` on both tasks; `retry_jitter=True` and `retry_backoff_max=300` on `process_log_for_alerts_task`)
- **Tasks without retry configuration** — Periodic cleanup tasks (`cleanup_accounts`, `cleanup_monitoring`, `cleanup_alerts_task`, and their sub-tasks) do not configure `autoretry_for` or backoff

---

## 🛡️ Security

| Feature | Implementation |
|---------|----------------|
| JWT Authentication | SimpleJWT with HS256, 15-min access / 7-day refresh |
| Password Hashing | Django PBKDF2 (default) |
| Token Hashing | SHA-256 for all verification, reset, and refresh tokens |
| Refresh Token Validation | Hash comparison against DB-stored session |
| Session Management | DB-tracked sessions with soft logout |
| Email Verification | Mandatory before login, 24-hour token expiry |
| Email Enumeration Prevention | Generic responses on all public auth endpoints |
| Rate Limiting | IP-based via `django-ratelimit` (5-10 req/min per endpoint) |
| Anonymous Throttling | 100 requests/day global via DRF `AnonRateThrottle` |
| Password Validation | Django's built-in validators (similarity, length, common, numeric) |
| CSRF Protection | Django CSRF middleware enabled |
| HSTS | 1-year duration (`SECURE_HSTS_SECONDS = 31536000`); `SECURE_HSTS_INCLUDE_SUBDOMAINS = False` and `SECURE_HSTS_PRELOAD = False` (intentionally disabled until a public domain and all HTTPS hosts are verified — produces 2 expected warnings in `check --deploy`) |
| SSL Redirect | `SECURE_SSL_REDIRECT = True` enforced in production (`ai_ops/settings/prod.py`) |
| Secure Cookies | `SESSION_COOKIE_SECURE` and `CSRF_COOKIE_SECURE` (production) |
| Clickjacking Protection | `X-Frame-Options: DENY` (production) |
| Content Type Sniffing | `SECURE_CONTENT_TYPE_NOSNIFF` (production) |
| Proxy SSL | `SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")` for Caddy / Railway reverse proxy support |
| Input Validation | Field-level and object-level serializer validation |
| Split Settings | Separate dev/prod configurations |
| Secret Management | All secrets via environment variables (`django-environ`) |

---

## 🗄️ Database

### Models

#### `accounts` App

| Model | Description |
|-------|-------------|
| **User** | Custom user model; email as primary identifier; `is_verified`, `auth_provider` (`local`/`google`), `provider_id` fields |
| **EmailVerificationToken** | SHA-256 hashed verification tokens with 24-hour expiry |
| **PasswordResetToken** | SHA-256 hashed reset tokens with 30-minute expiry |
| **UserSession** | Tracks active sessions; stores hashed refresh tokens; supports soft logout |

#### `monitoring` App

| Model | Description |
|-------|-------------|
| **Service** | Monitored service with name, slug (auto-generated), status, soft delete; unique per user |
| **Log** | Monitoring log entry with status (`success`/`warning`/`error`), severity, HTTP status code, response time, JSON metadata |

#### `alerts` App

| Model | Description |
|-------|-------------|
| **Alert** | Incident record with type (`error`/`downtime`/`high_latency`), severity, lifecycle status, trigger count, resolution notes |

### Key Relationships

```
User ──┬── EmailVerificationToken (1:N)
       ├── PasswordResetToken (1:N)
       ├── UserSession (1:N)
       └── Service (1:N, via created_by)
                └── Log (1:N)
                      └── Alert (N:1 via log, N:1 via service)
```

### Database Optimizations

- **Composite indexes** on frequently queried field combinations
- **Partial indexes** for active-only queries (e.g., `idx_active_alerts_per_service`)
- **Unique constraints** with conditions to enforce business rules (e.g., one active alert per service + type + key)
- **`select_related`** on all ViewSet querysets to prevent N+1 queries
- **`select_for_update`** for row-level locking in concurrent alert processing

---

## ⚡ Performance & Database Optimization

The project has undergone a targeted database and query-performance optimization pass. All optimizations are documented with benchmark evidence and PostgreSQL `EXPLAIN (ANALYZE, BUFFERS)` output.

### Query Optimization

#### N+1 Query Prevention — `select_related('service', 'service__created_by')`

The `LogViewSet` queryset uses `select_related('service', 'service__created_by')` to fetch the related `Service` and its `created_by` user via SQL `JOIN`s in a single query, rather than issuing separate queries per log entry:

```python
# monitoring/views.py — LogViewSet
queryset = (
    Log.objects
    .select_related('service', 'service__created_by')
    .order_by('-created_at')
)
```

**Without `select_related`:** 1 query for logs + N queries for related services/owners.
**With `select_related`:** The related `Service` and `service__created_by` are fetched through SQL `JOIN`s, eliminating the per-row lookup.

> **Note:** This optimization applies specifically to the `LogViewSet` queryset. It does not claim that all N+1 patterns throughout the entire project are eliminated — only that this specific queryset prevents the per-log `Service` lookup.

The `AlertViewSet` also uses `select_related('service')` for the same reason.

#### Browsable API `__str__` Optimization

The `Service` model's `__str__` method was simplified from:

```python
# Previous implementation
def __str__(self):
    return f"{self.name} ({self.created_by.email})"
```

to:

```python
# Current implementation
def __str__(self):
    return self.name
```

The previous implementation accessed `created_by.email`, which caused repeated `accounts_user` queries when Django/DRF rendered related `Service` objects through the browsable API (e.g., in dropdown selectors and related object displays). The simplified `__str__` avoids this unnecessary related-user database access during representation/rendering.

> **Note:** This optimization reduces unnecessary queries generated by Django/DRF's browsable API rendering. It does not change the actual Log API SQL query itself.

### Database Indexing

#### Django-Managed Indexes (defined in `models.py`)

**Log model indexes:**

| Index Name | Fields | Type | Purpose |
|------------|--------|------|---------|
| `idx_service_status` | `(service, status)` | Composite B-tree | Service + status filtering |
| `idx_created_at` | `(created_at)` | B-tree | Time-based ordering/filtering |
| `monitoring__status_e86d28_idx` | `(status)` | B-tree | Status filtering |
| `idx_error_logs` | `(status)` where `status='error'` | Partial B-tree | Error-only log queries |
| `idx_service_created` | `(service, created_at)` | Composite B-tree | Per-service time-range queries |
| `idx_log_response_time` | `(-response_time_ms)` | B-tree (descending) | Response-time ordering/filtering |

**Service model indexes:**

| Index Name | Fields | Type | Purpose |
|------------|--------|------|---------|
| `idx_user_status_deleted` | `(created_by, status, is_deleted)` | Composite B-tree | User-scoped service queries |
| `idx_service_created_at` | `(created_at)` | B-tree | Time-based ordering |

**Alert model indexes:**

| Index Name | Fields | Condition | Purpose |
|------------|--------|-----------|--------|
| `idx_alert_service_status` | `(service, status)` | — | Service + status filtering |
| `idx_alert_created_at` | `(created_at)` | — | Time-based ordering |
| `idx_service_alert_type` | `(service, alert_type)` | — | Per-service type filtering |
| `idx_service_severity` | `(service, severity)` | — | Per-service severity filtering |
| `idx_active_alerts_per_service` | `(service)` | `status ≠ resolved` | Active alerts only |
| `idx_active_ser_last_triggered` | `(service, last_triggered_at)` | `status ≠ resolved` | Active alert ordering |
| `idx_status_last_triggered` | `(status, last_triggered_at)` | — | Status + time ordering |

#### Response-Time Ordering Index

The `idx_log_response_time` index is defined in the Django `Log` model and managed via migration `0002_log_idx_log_response_time`:

```python
models.Index(
    fields=['-response_time_ms'],
    name='idx_log_response_time',
)
```

This B-tree index on `-response_time_ms` (descending) supports efficient ordering when the API is queried with `?ordering=-response_time_ms`. It allows PostgreSQL to retrieve results in the requested order without a full table sort.

#### PostgreSQL Trigram Message Search

Case-insensitive substring searches on the `message` field (via Django's `message__icontains` filter) are optimized using a **PostgreSQL GIN trigram index**.

**Terminology:**

| Term | What It Is |
|------|------------|
| `pg_trgm` | A **PostgreSQL extension** that provides trigram-based text similarity functions and operator classes. It must be enabled before any trigram index can be created. |
| `gin_trgm_ops` | The **trigram operator class** supplied by `pg_trgm`. It tells the GIN index how to decompose text into trigrams for indexing. |
| GIN index | The **index structure** (Generalized Inverted Index) used to store the trigram data. |
| `idx_log_message_trgm` | The **actual GIN index name** created on the `message` column via Django migration. |

**Extension requirement:**

The `pg_trgm` extension must exist before any trigram index can be created:

```sql
CREATE EXTENSION IF NOT EXISTS pg_trgm;
```

This is handled automatically by Django migration `0003_enable_pg_trgm` using `TrigramExtension()`.

**Index creation (via migration `0004_add_message_trigram_index`):**

```sql
CREATE INDEX idx_log_message_trgm
ON monitoring_log
USING gin (message gin_trgm_ops);
```

This GIN trigram index supports queries equivalent to `UPPER(message) LIKE UPPER('%search_term%')`, which is the SQL generated by Django's `message__icontains` lookup. The index allows PostgreSQL to use trigram matching instead of a sequential scan for substring searches.

> **Note:** The manually tested production index `idx_log_message_upper_trgm` (using `UPPER(message) gin_trgm_ops`) was validated during development. The Django-managed migration creates `idx_log_message_trgm` on the raw `message` column, which PostgreSQL can use for `icontains` queries depending on the collation and query plan.

### Benchmark Methodology

- **Database:** PostgreSQL 15+
- **Dataset sizes:** 10K, 50K, and 100K log records generated via `python manage.py generate_logs --count <N>`
- **Runs per operation:** 10
- **Measured operations:** List API, Detail API, filtering (status, status code, response time, message search), ordering (`-created_at`, `-response_time_ms`), pagination (page 100, deep cursor), admin changelist
- **Before/after comparison:** Baseline measurements taken before index creation; optimized measurements taken after index creation
- **Evidence:** PostgreSQL `EXPLAIN (ANALYZE, BUFFERS)` output captured for message search and response-time ordering before and after optimization

### Benchmark Results

#### Baseline Performance (Before Optimization)

| Operation | Dataset | Runs | Min (ms) | Median (ms) | Avg (ms) | Max (ms) |
|-----------|---------|------|----------|-------------|----------|----------|
| List API | 10K | 10 | 82 | 97 | 107.6 | 194 |
| Detail API | 10K | 10 | 81 | 103 | 118.4 | 198 |
| List API | 50K | 10 | 61 | 72.5 | 83.7 | 172 |
| Detail API | 50K | 10 | 59 | 73 | 76.1 | 125 |
| List API | 100K | 10 | 71 | 78.5 | 84.7 | 109 |
| Detail API | 100K | 10 | 45 | 70.5 | 78.9 | 116 |
| Filter — Status | 100K | 10 | 62 | 73.5 | 85.4 | 132 |
| Filter — Status Code | 100K | 10 | 40 | 49 | 49.2 | 57 |
| Filter — Min/Max Response Time | 100K | 10 | 45 | 49 | 77.8 | 154 |
| Filter — Message Search | 100K | 10 | 97 | 102 | 106.3 | 153 |
| Order — `-created_at` | 100K | 10 | 42 | 48.5 | 57.7 | 154 |
| Order — `-response_time_ms` | 100K | 10 | 91 | 95 | 126.7 | 202 |
| Pagination — Page 100 records | 100K | 10 | 52 | 55 | 56.1 | 61 |
| Pagination — Deep Cursor | 100K | 10 | 48 | 59.5 | 79.7 | 168 |
| Admin — Log changelist | 100K | 10 | 80.72 | 112.49 | 110.45 | 121.73 |

#### After Optimization (100K Dataset)

| Operation | Runs | Min (ms) | Median (ms) | Avg (ms) | Max (ms) |
|-----------|------|----------|-------------|----------|----------|
| Filter — Message Search | 10 | 75 | 98.5 | 99.5 | 121 |
| Order — `-response_time_ms` | 10 | 93 | 102 | 108.3 | 150 |

#### Before/After Comparison

| Operation | Metric | Before | After | Change |
|-----------|--------|--------|-------|--------|
| **Message Search** | Min | 97 ms | 75 ms | **22.68% faster** |
| | Median | 102 ms | 98.5 ms | **3.43% faster** |
| | **Average** | **106.3 ms** | **99.5 ms** | **6.40% faster** |
| | Max | 153 ms | 121 ms | **20.92% faster** |
| **`-response_time_ms`** | Min | 91 ms | 93 ms | 2.20% slower |
| | Median | 95 ms | 102 ms | 7.37% slower |
| | **Average** | **126.7 ms** | **108.3 ms** | **14.52% faster** |
| | Max | 202 ms | 150 ms | **25.74% faster** |

> **Honesty note:** The `-response_time_ms` ordering optimization improved average and max response times significantly (14.52% and 25.74% faster respectively), but min and median measurements showed slight regressions (2.20% and 7.37% slower). This is consistent with B-tree index behavior where the index reduces worst-case variance but may introduce marginal overhead on already-fast queries. The message search optimization showed consistent improvement across all metrics.

### Benchmark Evidence

All benchmark data and evidence is stored in `docs/benchmarks/`:

| Asset | Path |
|-------|------|
| Benchmark Results CSV | [benchmark-results.csv](docs/benchmarks/benchmark-results.csv) |
| Benchmarks After Optimization | [benchmarks_after_optimization.png](docs/benchmarks/screenshots/after/benchmarks_after_optimization.png) |
| Performance After 100K | [performance_optimization_after_after_100k.png](docs/benchmarks/screenshots/after/performance_optimization_after_after_100k.png) |
| Database After Optimization | [database_after_optimization.png](docs/benchmarks/screenshots/after/database_after_optimization.png) |
| EXPLAIN — Message Search (Before) | [postgresql-explain-message-search-before.png](docs/benchmarks/screenshots/before/postgresql-explain-message-search-before.png) |
| EXPLAIN — Message Search (After) | [postgresql-explain-message-search-after.png](docs/benchmarks/screenshots/after/postgresql-explain-message-search-after.png) |
| EXPLAIN — Response-Time Ordering (Before) | [postgresql-explain-order-response-time-before.png](docs/benchmarks/screenshots/before/postgresql-explain-order-response-time-before.png) |
| EXPLAIN — Response-Time Ordering (After) | [postgresql-explain-order-response-time-after.png](docs/benchmarks/screenshots/after/postgresql-explain-order-response-time-after.png) |
| Benchmarks Before Optimization | [benchmarks_before_optimization.png](docs/benchmarks/screenshots/before/benchmarks_before_optimization.png) |
| Database Before Optimization | [database_before_optimization.png](docs/benchmarks/screenshots/before/database_before_optimization.png) |
| 10K Database Size | [10k-database-size.png](docs/benchmarks/screenshots/before/10k-database-size.png) |
| 50K Database Size | [50k-database-size.png](docs/benchmarks/screenshots/before/50k-database-size.png) |
| 100K Database Size | [100k-database-size.png](docs/benchmarks/screenshots/before/100k-database-size.png) |

---

## 📦 API Response Format

### Success Response

```json
{
  "message": "Login successful.",
  "tokens": {
    "access": "eyJhbGciOiJIUzI1NiIs...",
    "refresh": "eyJhbGciOiJIUzI1NiIs..."
  }
}
```

### Paginated Response (Cursor)

```json
{
  "next": "http://localhost:8000/api/v1/monitoring/logs/?cursor=cD0yMDI2...",
  "previous": null,
  "results": [
    {
      "id": 1,
      "service": 1,
      "service_name": "Auth Service",
      "status": "error",
      "status_code": 500,
      "response_time_ms": 3200,
      "message": "Database connection failed",
      "created_at": "2026-07-20T10:30:00Z"
    }
  ]
}
```

### Validation Error

```json
{
  "email": [
    "A user with this email already exists."
  ],
  "password": [
    "This password is too common."
  ]
}
```

### Authentication Error

```json
{
  "detail": "Authentication credentials were not provided."
}
```

---

## 🧪 Testing

AI Ops includes a comprehensive automated test suite built with **pytest**, **pytest-django**, and **factory_boy**.

### Testing Architecture

The test suite follows a layered testing strategy:

```
tests/
├── conftest.py            # Shared fixtures (user, service, log, alert, api_client)
├── factories/             # factory_boy test data factories
├── accounts/              # Accounts unit tests (models, services, views, serializers, tasks, etc.)
├── monitoring/            # Monitoring unit tests (models, views, filters, pagination, services, etc.)
├── alerts/                # Alerts unit tests (models, views, filters, pagination, services, etc.)
├── apis/                  # End-to-end API tests (auth, logs, alerts, health)
└── integration/           # Cross-component integration workflow tests
```

| Layer | Purpose | Location |
|-------|---------|----------|
| **Unit Tests** | Test individual components in isolation (models, serializers, services, tasks, filters, pagination, URLs, views) | `tests/accounts/`, `tests/monitoring/`, `tests/alerts/` |
| **API Tests** | Test complete HTTP request/response cycles against all API endpoints | `tests/apis/` |
| **Integration Tests** | Test cross-component workflows end-to-end | `tests/integration/` |
| **Factory Tests** | Validate factory_boy factories produce correct test data | `tests/factories/test_factories.py` |

### Testing Stack

| Tool | Purpose |
|------|---------|
| `pytest` | Test runner with auto-discovery and rich assertion introspection |
| `pytest-django` | Django integration — database access, settings overrides, live server |
| `pytest-cov` | Coverage measurement plugin for pytest |
| `factory_boy` | Declarative test data factories used alongside pytest fixtures and direct ORM setup |
| `Faker` | Realistic fake data generation for factory fields |
| `coverage` | Code coverage analysis and reporting |

### Test Data Factories

Declarative test data factories are defined in `tests/factories/` using `factory_boy` and are used across `tests/alerts/`, `tests/apis/`, `tests/integration/`, and selected `tests/accounts/` and `tests/monitoring/` modules, while existing `accounts` and `monitoring` unit tests retain their direct ORM setup, mocks, and fixture-based test patterns:

| Factory | Model | Key Defaults |
|---------|-------|--------------|
| `UserFactory` | `accounts.User` | Verified, active, `Password@123` |
| `ServiceFactory` | `monitoring.Service` | Active status, auto-generated name |
| `LogFactory` | `monitoring.Log` | Success status, 200 status code, 150ms response |
| `AlertFactory` | `alerts.Alert` | Error type, open status, medium severity |
| `EmailVerificationTokenFactory` | `accounts.EmailVerificationToken` | Sequential token hashes |
| `PasswordResetTokenFactory` | `accounts.PasswordResetToken` | Sequential token hashes |
| `UserSessionFactory` | `accounts.UserSession` | Active session with hashed refresh token |

### Shared Fixtures

Reusable pytest fixtures are centralized in `tests/conftest.py`:

| Fixture | Description |
|---------|-------------|
| `user` | Creates a verified, active user via `UserFactory` |
| `another_user` | Creates a second user for multi-user tests |
| `service` | Creates a monitoring service via `ServiceFactory` |
| `log` | Creates a monitoring log entry via `LogFactory` |
| `alert` | Creates an alert via `AlertFactory` |
| `client` | Django test `Client` instance |
| `api_client` | DRF `APIClient` instance (unauthenticated) |
| `authenticated_user` | Alias for `user` fixture |
| `authenticated_api_client` | DRF `APIClient` with `force_authenticate` |

App-specific fixtures (e.g., `tests/monitoring/conftest.py`) provide additional helpers like URL fixtures and log creation utilities.

### Unit Tests

Each Django app has comprehensive unit tests covering:

**Accounts** (`tests/accounts/`) — 9 test modules:
- `test_models.py` — User, token, and session model behavior
- `test_managers.py` — Custom `UserManager` creation methods
- `test_serializers.py` — Serializer validation and output formatting
- `test_services.py` — Authentication business logic (register, login, verify, reset, Google OAuth)
- `test_views.py` — View layer HTTP responses and error handling
- `test_tasks.py` — Celery cleanup task execution
- `test_tokens.py` — JWT token generation and decoding
- `test_urls.py` — URL routing and resolution
- `test_utils.py` — Token hashing and email sending utilities

**Monitoring** (`tests/monitoring/`) — 12 test modules:
- `test_models.py` — Service and Log model behavior, constraints, indexes
- `test_serializers.py` — Read/write serializer validation
- `test_views.py` — LogViewSet and HealthCheckAPIView responses
- `test_tasks.py` — Celery alert processing and cleanup tasks
- `test_filters.py` — Log filtering (status, service, time range, response time, message search)
- `test_pagination.py` — Cursor-based pagination behavior
- `test_urls.py` — URL routing and resolution
- `test_alert_service.py` — Alert rule engine (error detection, latency detection, deduplication, cooldown)
- `test_benchmark_service.py` — BenchmarkService utility methods (timing, memory, API, queryset, CSV, markdown)
- `test_cleanup_service.py` — Log retention cleanup logic
- `test_generate_logs_command.py` — Bulk log generation management command
- `test_health_service.py` — Health check orchestrator (application, database, Redis, Celery, Beat)

**Alerts** (`tests/alerts/`) — 9 test modules:
- `test_models.py` — Alert model behavior, lifecycle, constraints
- `test_serializers.py` — Read/write/resolve serializer validation
- `test_views.py` — `AlertViewSet` create, list, retrieve, and resolve workflow (`PUT`/`PATCH`/`DELETE` blocked)
- `test_tasks.py` — Celery notification dispatch and cleanup tasks
- `test_filters.py` — Alert filtering (status, type, severity, time ranges, trigger count, message)
- `test_pagination.py` — Cursor-based pagination behavior
- `test_cleanup_service.py` — Resolved alert cleanup logic
- `test_email_service.py` — Resend email delivery for alert notifications
- `test_notification_service.py` — Notification orchestrator (provider isolation, feature flags)

### API Tests

End-to-end API tests in `tests/apis/` validate complete HTTP request/response cycles:

| Test Module | Endpoints Tested |
|-------------|------------------|
| `test_auth.py` | Registration, login, email verification, password reset, refresh, logout |
| `test_logs.py` | Log creation, listing, retrieval, filtering, pagination |
| `test_alerts.py` | Alert creation, listing, retrieval, resolve workflow, filtering, pagination |
| `test_health.py` | Health check endpoint responses |

Endpoints are tested for:
- ✔ Authentication and authorization
- ✔ Input validation and error responses
- ✔ Permission enforcement (authenticated vs. unauthenticated)
- ✔ Success and failure cases
- ✔ Pagination and cursor navigation
- ✔ Filtering with query parameters
- ✔ Supported resource operations (create, list, retrieve, and alert resolve) and blocked HTTP methods (`405` on `PUT`/`PATCH`/`DELETE`)
- ✔ Health endpoint availability

### Integration Tests

Cross-component workflow tests in `tests/integration/` verify end-to-end pipelines:

| Test Module | Workflow |
|-------------|----------|
| `test_login_workflow.py` | Full login flow: credentials → session creation → JWT issuance |
| `test_email_verification_workflow.py` | Registration → token generation → email verification → verified status |
| `test_password_reset_workflow.py` | Reset request → token → password change → session invalidation |
| `test_log_to_alert.py` | Log ingestion → alert rule evaluation → alert creation/deduplication |
| `test_alert_notification.py` | Alert creation → Celery task → notification dispatch (email, Slack) |
| `test_monitoring_pipeline.py` | Monitoring API → Celery pipeline handoff |
| `test_health_monitoring.py` | Health check orchestrator → subsystem verification |
| `test_permission_workflow.py` | Global permission boundaries (authenticated vs. unauthenticated access) |

### Current Verification Status

| Check | Scope | Result |
|-------|-------|--------|
| Test discovery (`python -m pytest --collect-only -q`) | Entire `tests/` suite | **903 tests collected** |
| Latest targeted run (`python -m pytest tests/monitoring/test_views.py`) | Monitoring views & `HealthCheckAPIView` | **64 passed** |
| Full-suite re-run on current `HEAD` | All 903 collected tests | **Pending** — full-suite pass summary on the latest `HEAD` has not yet been confirmed |

> **Note:** The historical reports and screenshots under `docs/testing_reports/` and `docs/testing/` capture earlier test suite runs (for example, `docs/testing_reports/coverage-report.txt` records 793 items at that milestone) and are preserved for reference. Current collection stands at 903 tests, with the monitoring view suite (`64 passed`) verified most recently after commit `87093df`.

### Test Commands

```powershell
# Run all tests
python -m pytest -v

# Run monitoring view tests (latest verified: 64 passed)
python -m pytest tests/monitoring/test_views.py -v

# Run accounts tests
python -m pytest tests/accounts/ -v

# Run monitoring tests
python -m pytest tests/monitoring/ -v

# Run alerts tests
python -m pytest tests/alerts/ -v

# Run API tests
python -m pytest tests/apis/ -v

# Run integration tests
python -m pytest tests/integration/ -v

# Run factory tests
python -m pytest tests/factories/ -v

# Run tests with coverage
python -m pytest --cov=accounts --cov=monitoring --cov=alerts -v

# Generate HTML coverage report
python -m pytest --cov=accounts --cov=monitoring --cov=alerts --cov-report=html -v

# Generate terminal coverage report
python -m pytest --cov=accounts --cov=monitoring --cov=alerts --cov-report=term-missing -v
```

### Pytest Configuration

The project uses `pytest.ini` for test configuration:

```ini
[pytest]
DJANGO_SETTINGS_MODULE = ai_ops.settings.dev
python_files = tests.py test_*.py *_tests.py
python_classes = Test*
python_functions = test_*
```

### Test Reports & Evidence

Test execution evidence is preserved in the `docs/` directory:

**`docs/testing_reports/`** — Text-based test and coverage reports:

| Report | Contents |
|--------|---------|
| `accounts-unit-test.txt` | Accounts unit test execution output |
| `monitoring-unit-test.txt` | Monitoring unit test execution output |
| `alerts-unit-test.txt` | Alerts unit test execution output |
| `api-tests-reports.txt` | API test execution output |
| `integration-tests-report.txt` | Integration test execution output |
| `coverage-report.txt` | Full coverage report with line-by-line analysis |

**`docs/testing/`** — Screenshots demonstrating successful test execution:

| Screenshot | Evidence |
|------------|----------|
| `all_tests_passed.png` | Full test suite passing |
| `accounts_unit_test_part1.png`, `part2.png` | Accounts unit test results |
| `monitoring_unit_test_part1.png`, `part2.png` | Monitoring unit test results |
| `alerts_unit_test_part1.png`, `part2.png` | Alerts unit test results |
| `api_tests_part1.png`, `part2.png` | API test results |
| `integration_tests_passed_part1.png`, `part2.png` | Integration test results |
| `coverage_report_01.png` – `06.png` | Coverage report screenshots |
| `pytest-installed.png` | pytest installation verification |
| `factory-boy-installed.png` | factory_boy installation verification |
| `factoryboy-tests-passed.png` | Factory test results |
| `fixtures-loaded.png` | Shared fixture loading verification |
| `testing-directory-structure.png` | Test directory structure |
| `pytest-initial-run.png` | Initial pytest configuration run |

---

## 🏭 Production Readiness

The following production practices are already implemented:

| Practice | Status |
|----------|:------:|
| Service layer architecture | ✅ |
| Read/write serializer separation | ✅ |
| Cursor-based pagination | ✅ |
| Advanced filtering (django-filter) | ✅ |
| JWT authentication (SimpleJWT) | ✅ |
| OAuth 2.0 (Google) | ✅ |
| Background task processing (Celery) | ✅ |
| Periodic task scheduling (Celery Beat) | ✅ |
| Redis broker & result backend | ✅ |
| Resend email delivery | ✅ |
| Asynchronous notification system | ✅ |
| Rate limiting (per-endpoint) | ✅ |
| Environment variable management | ✅ |
| Split dev/prod settings | ✅ |
| Production security hardening (SSL redirect, 1-year HSTS, secure cookies; HSTS subdomains/preload intentionally deferred) | ✅ |
| Structured logging | ✅ |
| WhiteNoise static file serving | ✅ |
| Database indexing & constraints | ✅ |
| N+1 query prevention | ✅ |
| PostgreSQL trigram search (pg_trgm + GIN) | ✅ |
| Response-time ordering index | ✅ |
| Performance benchmarking infrastructure | ✅ |
| Transaction safety (`atomic`, `on_commit`) | ✅ |
| Race condition handling (row locking, IntegrityError recovery) | ✅ |
| Alert deduplication & cooldown | ✅ |
| Retry strategy with exponential backoff (`process_log_for_alerts_task` with jitter, `dispatch_alert_notifications_task`) | ✅ |
| Data retention & cleanup automation | ✅ |
| OpenAPI 3.0 documentation | ✅ |
| HTML email templates | ✅ |
| Custom Django admin interface | ✅ |
| Dockerized development environment | ✅ |
| Dockerized production environment | ✅ |
| Production-grade Dockerfile | ✅ |
| Docker health checks (PostgreSQL, Redis, Django Web) | ✅ |
| Health check API endpoint (exempt from auth/permissions/throttling) | ✅ |
| Gunicorn production server (`gunicorn.conf.py`) | ✅ |
| Caddy reverse proxy (`Caddyfile`, local HTTPS verified) | ✅ |
| Railway cloud deployment (previous) | ✅ |
| OCI self-hosted deployment | 🚧 In Progress |
| Comprehensive pytest test suite | ✅ |
| factory_boy test data factories | ✅ |
| Unit / API / Integration tests | ✅ |
| Code coverage reporting | ✅ |

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork** the repository.
2. **Create a feature branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Follow existing patterns** — service layer, serializer separation, schema decorators.
4. **Write clear commit messages** — use conventional commits where possible.
5. **Add or update OpenAPI schemas** for any new endpoints.
6. **Write tests** — add unit tests for new services and models, API tests for new endpoints.
7. **Run the test suite** — ensure all tests pass before submitting:
   ```bash
   pytest -v
   ```
8. **Submit a Pull Request** with a clear description of the changes.

### Code Style

- Follow PEP 8 conventions.
- Use type hints in service layer functions.
- Keep views thin — delegate business logic to services.
- Use `transaction.atomic()` for multi-step database operations.
- Use `transaction.on_commit()` for Celery task dispatch.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

Copyright © 2026 Himanshu Shekhar Das

---

## 👤 Maintainer

| Field | Details |
|-------|---------|
| **Name** | Himanshu Shekhar Das |
| **GitHub** | [@Him-Anshu26](https://github.com/Him-Anshu26) |
| **LinkedIn** | [Himanshu Sh. Das](https://linkedin.com/in/himanshu-sh-das) |
| **Email** | hsdhimanshu41@gmail.com |

---

<div align="center">

**Built with Django REST Framework** · **Previously Deployed on Railway** · **OCI Deployment In Progress** · **Designed for Production**

</div>
