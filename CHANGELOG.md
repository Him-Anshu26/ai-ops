# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

#### Performance Benchmarking Infrastructure
- Reusable `BenchmarkService` class (`monitoring/services/benchmark_service.py`) providing standardized methods for measuring API endpoint response times, database query execution times, memory usage, and system resource capture.
- System info capture: PostgreSQL version, CPU count, total/available memory.
- Timing utilities: `time_function()`, `time_queryset()`, `time_api_call()` with configurable runs and statistical aggregation (min, median, average, max).
- Memory profiling via `memory-profiler` integration.
- CSV export to `docs/benchmarks/benchmark-results.csv` with headers: `operation`, `dataset`, `runs`, `min_ms`, `median_ms`, `average_ms`, `max_ms`, `benchmark_phase`.
- Markdown report generation to `docs/benchmarks/screenshots/` for human-readable benchmark summaries.
- `generate_logs` management command (`monitoring/management/commands/generate_logs.py`) for bulk generation of realistic monitoring log data (10K, 50K, 100K records) used in benchmark testing.

#### Database Indexing — Response Time Ordering
- Added `idx_log_response_time` B-tree index on `Log.response_time_ms` (descending) via Django migration `0002_log_idx_log_response_time`.
- Supports efficient `ORDER BY response_time_ms DESC` without full-table sorting.

#### Database Indexing — PostgreSQL Trigram Search
- Enabled `pg_trgm` PostgreSQL extension via Django migration `0003_enable_pg_trgm` using `TrigramExtension()`.
- Added GIN trigram index `idx_log_message_trgm` on `Log.message` via Django migration `0004_add_message_trigram_index`.
- Supports efficient case-insensitive substring search (`message__icontains`) by allowing PostgreSQL to use trigram matching instead of sequential scans.

#### Benchmark Evidence
- `docs/benchmarks/benchmark-results.csv` — Raw benchmark data for 10K, 50K, and 100K datasets across 15 operations (before optimization) and 2 operations (after optimization).
- `docs/benchmarks/screenshots/before/` — Pre-optimization screenshots including PostgreSQL `EXPLAIN (ANALYZE, BUFFERS)` output for message search and response-time ordering.
- `docs/benchmarks/screenshots/after/` — Post-optimization screenshots including PostgreSQL `EXPLAIN (ANALYZE, BUFFERS)` output confirming index usage.

#### Tests
- `tests/monitoring/test_benchmark_service.py` — Comprehensive unit tests for `BenchmarkService` (system info capture, timing utilities, memory profiling, API/queryset measurement, CSV/markdown generation).
- `tests/monitoring/test_generate_logs_command.py` — Unit tests for the `generate_logs` management command.

### Changed

#### Query Optimization
- `Service.__str__()` simplified from `f"{self.name} ({self.created_by.email})"` to `self.name`. The previous implementation accessed `created_by.email`, causing repeated `accounts_user` queries when Django/DRF rendered related `Service` objects in the browsable API (dropdown selectors, related object displays).

#### README Documentation
- Added "Performance & Database Optimization" section documenting query optimizations, database indexing strategy, benchmark methodology, benchmark results with before/after comparison tables, and benchmark evidence assets.
- Updated project status table with Performance Benchmarking Infrastructure, Database Query Optimization, and PostgreSQL Trigram Search capabilities.
- Updated documentation structure to include `docs/benchmarks/` directory.
- Updated documentation assets table with benchmark CSV and screenshot paths.
- Updated project structure tree to include `benchmark_service.py`, `generate_logs.py`, monitoring migrations (`0002`–`0004`), `test_benchmark_service.py`, and `test_generate_logs_command.py`.
- Updated monitoring test module count from 11 to 13.
- Updated production readiness table with PostgreSQL trigram search, response-time ordering index, and performance benchmarking infrastructure entries.

#### CHANGELOG
- Added `[Unreleased]` section documenting performance optimization, benchmarking infrastructure, and database indexing work.

### Performance

#### Benchmark Results (100K Dataset — Before/After)

| Operation | Metric | Before | After | Change |
|-----------|--------|--------|-------|--------|
| **Message Search** | Average | 106.3 ms | 99.5 ms | **6.40% faster** |
| | Max | 153 ms | 121 ms | **20.92% faster** |
| **`-response_time_ms` Ordering** | Average | 126.7 ms | 108.3 ms | **14.52% faster** |
| | Max | 202 ms | 150 ms | **25.74% faster** |

> **Note:** The `-response_time_ms` ordering optimization improved average and max response times significantly, but min and median measurements showed slight regressions (2.20% and 7.37% slower). This is consistent with B-tree index behavior where the index reduces worst-case variance.

### Dependencies

- Added `psutil==7.2.2` — System resource monitoring for benchmark infrastructure.
- Added `memory-profiler==0.61.0` — Memory usage profiling for benchmark infrastructure.

### Migrations

- `monitoring/0002_log_idx_log_response_time` — Adds `idx_log_response_time` B-tree index on `Log.response_time_ms` (descending).
- `monitoring/0003_enable_pg_trgm` — Enables the `pg_trgm` PostgreSQL extension using `TrigramExtension()`.
- `monitoring/0004_add_message_trigram_index` — Creates `idx_log_message_trgm` GIN trigram index on `Log.message` for efficient `icontains` filtering.

---

## [2.1.0] — 2026-08-06

### Added

#### Testing Infrastructure
- Comprehensive automated test suite built with **pytest** (`v9.1.1`), **pytest-django** (`v4.12.0`), and **pytest-cov** (`v7.1.0`).
- `pytest.ini` configuration file specifying `DJANGO_SETTINGS_MODULE`, test discovery patterns, and naming conventions.
- Layered testing architecture: unit tests, API tests, integration tests, and factory self-tests.

#### Test Data Factories (`tests/factories/`)
- Integrated **factory_boy** (`v3.3.3`) and **Faker** (`v40.36.0`) for declarative test data generation.
- `UserFactory` — Creates verified, active users with hashed passwords.
- `ServiceFactory` — Creates monitoring services with auto-generated names and active status.
- `LogFactory` — Creates monitoring log entries with success status and realistic defaults.
- `AlertFactory` — Creates alert records with error type, open status, and unique alert keys.
- `EmailVerificationTokenFactory` — Creates email verification tokens with sequential hashes.
- `PasswordResetTokenFactory` — Creates password reset tokens with sequential hashes.
- `UserSessionFactory` — Creates active user sessions with hashed refresh tokens.
- `test_factories.py` — Self-tests validating all factories produce correct model instances.

#### Shared Fixtures (`tests/conftest.py`)
- Centralized reusable pytest fixtures: `user`, `another_user`, `service`, `log`, `alert`, `client`, `api_client`, `authenticated_user`, `authenticated_api_client`.
- App-specific `conftest.py` modules (e.g., `tests/monitoring/conftest.py`) providing URL fixtures and helper utilities.

#### Unit Tests
- **Accounts** (`tests/accounts/`) — 9 test modules covering models, managers, serializers, services, views, tasks, tokens, URLs, and utilities.
- **Monitoring** (`tests/monitoring/`) — 11 test modules covering models, serializers, views, tasks, filters, pagination, URLs, alert service, cleanup service, and health service.
- **Alerts** (`tests/alerts/`) — 9 test modules covering models, serializers, views, tasks, filters, pagination, cleanup service, email service, and notification service.

#### API Tests (`tests/apis/`)
- End-to-end HTTP request/response tests for all API endpoints.
- `test_auth.py` — Registration, login, email verification, password reset, token refresh, logout.
- `test_logs.py` — Log creation, listing, retrieval, filtering, pagination.
- `test_alerts.py` — Alert creation, listing, retrieval, resolve workflow, filtering, pagination.
- `test_health.py` — Health check endpoint responses and status codes.

#### Integration Tests (`tests/integration/`)
- Cross-component workflow tests verifying end-to-end pipelines:
  - `test_login_workflow.py` — Credentials → session creation → JWT issuance.
  - `test_email_verification_workflow.py` — Registration → token generation → email verification → verified status.
  - `test_password_reset_workflow.py` — Reset request → token → password change → session invalidation.
  - `test_log_to_alert.py` — Log ingestion → alert rule evaluation → alert creation/deduplication.
  - `test_alert_notification.py` — Alert creation → Celery task → notification dispatch (email, Slack).
  - `test_monitoring_pipeline.py` — Monitoring API → Celery pipeline handoff.
  - `test_health_monitoring.py` — Health check orchestrator → subsystem verification.
  - `test_permission_workflow.py` — Global permission boundaries (authenticated vs. unauthenticated access).

#### Coverage Reporting
- **coverage** (`v7.15.3`) integrated for code coverage measurement.
- Coverage reports generated via `pytest --cov` with support for terminal, HTML, and text output.

#### Testing Documentation
- `docs/testing/` — 23 screenshots documenting test execution: all tests passing, per-app unit test results, API tests, integration tests, coverage reports, pytest installation, factory_boy installation, fixture loading, and test directory structure.
- `docs/testing_reports/` — 6 text-based reports: `accounts-unit-test.txt`, `monitoring-unit-test.txt`, `alerts-unit-test.txt`, `api-tests-reports.txt`, `integration-tests-report.txt`, `coverage-report.txt`.

### Changed

#### README Documentation
- Replaced outdated "no tests" notice with comprehensive testing section documenting architecture, factories, fixtures, unit/API/integration tests, commands, coverage, and reports.
- Updated project structure tree to include `tests/` directory with all subdirectories and test files.
- Added `docs/testing/` and `docs/testing_reports/` to project structure and documentation assets.
- Added `docs/api/` (OpenAPI YAML) to project structure and documentation assets.
- Added `pytest.ini` to project structure.
- Updated project status table with testing capabilities (test suite, factories, unit tests, API tests, integration tests, coverage).
- Updated production readiness table with testing entries.
- Added testing dependencies (pytest, pytest-django, pytest-cov, factory_boy, Faker, coverage) to tech stack.
- Updated contributing guidelines with testing requirements (`pytest -v`).

#### CHANGELOG
- Added `[2.1.0]` release documenting complete testing infrastructure evolution.

### Dependencies

- Added `pytest==9.1.1` — Test runner.
- Added `pytest-django==4.12.0` — Django integration for pytest.
- Added `pytest-cov==7.1.0` — Coverage plugin for pytest.
- Added `factory_boy==3.3.3` — Declarative test data factories.
- Added `Faker==40.36.0` — Realistic fake data generation.
- Added `coverage==7.15.3` — Code coverage measurement.
- Added `iniconfig==2.3.0` — INI file configuration parsing (pytest dependency).
- Added `pluggy==1.6.0` — Plugin management framework (pytest dependency).

---


## [2.0.0] — 2026-07-28

### Added

#### Email System — Resend Migration
- Migrated production email delivery from Gmail SMTP to the **Resend API** (`resend` Python SDK v2.34.0).
- `send_email()` utility in `accounts/utils.py` now uses `resend.Emails.send()` for all outbound email.
- Added `RESEND_API_KEY` environment variable for Resend API authentication.
- Production email sending for registration verification, password reset, and alert notifications all use Resend.

#### Notification System
- Implemented a complete asynchronous notification pipeline with clean, layered architecture:
  - **Alert** → **Celery Task** → **Notification Service** → **Email Service** → **Resend API**
- `dispatch_alert_notifications_task` Celery task handles asynchronous notification dispatch.
- `notification_service.py` orchestrates notification providers with per-provider error isolation.
- `email_service.py` delivers alert emails via the Resend API.
- Notification tasks dispatched via `transaction.on_commit()` ensuring alerts exist in the database before workers process them.
- Feature flags `EMAIL_NOTIFICATIONS_ENABLED` and `SLACK_NOTIFICATIONS_ENABLED` toggle notification channels independently.
- Slack notification placeholder (`slack_service.py`) structured for future Incoming Webhooks integration.

#### Railway Deployment
- Deployed the application to **Railway** as a multi-service stack:
  - Django Web (Gunicorn)
  - PostgreSQL (managed)
  - Redis (message broker & result backend)
  - Celery Worker (asynchronous task processing)
  - Celery Beat (periodic task scheduling)
- Custom Railway start commands for each service.
- Redis communicates with Django and Celery over Railway's internal private network.
- All secrets and configuration managed via Railway's environment variable interface.
- Health checks via `GET /api/v1/health/` for Railway service monitoring.

#### Static File Serving
- Integrated **WhiteNoise** (`v6.12.0`) for production static file serving.
- Configured `CompressedManifestStaticFilesStorage` for cache-busting and Gzip/Brotli compression.
- WhiteNoise middleware added to the Django middleware stack in `base.py`.
- `collectstatic` runs during Docker image build so containers serve static files immediately on startup.

#### Health Check Endpoint
- Production health endpoint at `GET /api/v1/health/` with comprehensive subsystem verification.
- Health service (`monitoring.services.health_service`) checks: application, database (`SELECT 1`), Redis (`PING`), Celery (broker + worker `inspect().ping()`), and Celery Beat (structured placeholder).
- Returns HTTP 200 when healthy, HTTP 503 when any subsystem is unhealthy.
- Unauthenticated — accessible for Docker HEALTHCHECK, Railway probes, and load balancer health checks.
- Response includes environment, Django version, hostname, API version, uptime, and response time metadata.

#### Notification Screenshots
- Added notification screenshots under `docs/screenshots/`:
  - `email-verification-notification.png` — Email verification notification.
  - `high-latency-alert-notification.png` — High latency alert notification.
  - `critical-error-alert-notification.png` — Critical error alert notification.

#### Environment Variables
- Added `RESEND_API_KEY` — Resend API key for production email delivery.
- Added `EMAIL_PROVIDER` — Email provider identifier (default: `console`).
- Added `CSRF_TRUSTED_ORIGINS` — Comma-separated trusted origins for CSRF in production.
- Added `WEB_CONCURRENCY` — Gunicorn worker count (default: `4`).
- Added `PORT` — Port Gunicorn binds to (default: `8000`).
- Added `DJANGO_SETTINGS_MODULE` — Settings module path.

### Changed

#### Email Migration
- Replaced Gmail SMTP (`django.core.mail.backends.smtp.EmailBackend`) with Resend API for all production email delivery.
- Removed `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` from required environment variables.
- `accounts/utils.py` `send_email()` function now uses `resend.Emails.send()` directly instead of Django's `send_mail`.

#### Notification Architecture
- Alert notification dispatch moved to a clean service layer: Notification Service → Email Service → Resend API.
- Notification orchestration fully isolated from alert processing — provider failures never interrupt the alert lifecycle.

#### Security Hardening
- Added `SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")` to production settings for Railway / reverse proxy support.

#### Admin Interface
- `ServiceAdmin` with bulk status actions (`active`/`down`/`maintenance`) and auto-assigned `created_by`.
- `AlertAdmin` with bulk lifecycle actions, autocomplete fields, and date hierarchy.

### Improved

#### Docker Configuration
- Production Docker Compose (`docker-compose.prod.yml`) now includes `static_volume` and `media_volume` for persistent static and media file storage.
- All services use `restart: unless-stopped` restart policies.
- All services communicate over a dedicated `ai_ops_network` bridge network.
- Celery Worker and Celery Beat containers include `stop_grace_period: 30s` for graceful shutdown.
- Docker health checks use Python's built-in `urllib.request` instead of `wget`/`curl` for zero additional dependencies.

#### Production Dockerfile
- OCI image labels added (title, description, source, license, vendor, version).
- `collectstatic` runs at build time with placeholder environment variables so the image is production-ready.
- Non-root `appuser` with dedicated group for container security.
- Layer caching optimization — `requirements.txt` copied separately before source code.
- Python environment variables set: `PYTHONDONTWRITEBYTECODE`, `PYTHONUNBUFFERED`, `PIP_NO_CACHE_DIR`.

#### Celery Integration
- Celery fully integrated with Redis as broker and result backend.
- `broker_connection_retry_on_startup = True` for robust startup behavior.
- Alert processing occurs after successful database commit via `transaction.on_commit()`.
- Exponential backoff with jitter retry strategy for `ConnectionError` and `DatabaseError`, max 5 retries.
- Soft time limit (300s) and hard time limit (600s) on all tasks.

#### Structured Logging
- Standardized log format: `[{asctime}] {levelname} {name}: {message}`.
- Dedicated loggers: `django`, `ai_ops`, `monitoring`, `alerts` — all at INFO level with no propagation.
- Comprehensive logging coverage: user lifecycle, alert evaluation, notification dispatch, cleanup tasks, race condition recovery, and Celery task execution.

#### README Documentation
- Updated badges to `for-the-badge` style with Railway and Resend badges.
- Added Deployment section documenting Railway multi-service architecture.
- Rebuilt environment variables section with categorized tables (Core, Database, Celery & Redis, Email/Resend, Notifications, OAuth & URLs, Production).
- Added notification screenshots to the Notifications section.
- Updated architecture diagrams to include Notification Service, Email Service, and Resend API.
- Documented WhiteNoise static file serving configuration.
- Documented structured logging with logger table and log coverage.
- Updated Health Check section documenting Docker, Railway, and load balancer probe support.
- Added Health endpoint to API Endpoints table.
- Updated Production Readiness table with Resend, Railway, WhiteNoise, and notification system entries.
- Removed outdated Roadmap items (Kubernetes, Static File Serving — now completed).
- Updated authentication flow to reference Resend instead of SMTP.
- Improved overall formatting and recruiter appeal.

### Fixed

- Fixed Docker health check failures caused by missing `wget` in slim Python image — uses built-in `urllib.request`.
- Fixed container startup reliability — `depends_on` with `service_healthy` condition prevents premature service starts.
- Race condition in concurrent alert creation resolved with `SELECT FOR UPDATE` row-level locking and `IntegrityError` recovery fallback.
- `transaction.on_commit()` used for Celery task dispatch to prevent `DoesNotExist` errors when workers execute before transaction commit.

### Infrastructure

- Railway deployment configured with custom start commands for each service.
- Redis internal networking on Railway for private communication between services.
- WhiteNoise middleware integrated for zero-dependency static file serving in production.
- `CompressedManifestStaticFilesStorage` configured for cache-busting static assets.
- Docker Compose networks (`ai_ops_network`) for service isolation.
- Production Docker Compose with persistent volumes for PostgreSQL data, static files, and media.

---

## [1.0.0] — 2026-07-20

### Added

#### Authentication & User Management (`accounts`)
- Custom `User` model with email-based authentication — username field removed entirely.
- JWT authentication via `djangorestframework-simplejwt` with 15-minute access tokens and 7-day refresh tokens.
- Session-based token management — each login creates a database-tracked `UserSession` with SHA-256 hashed refresh tokens.
- Google OAuth 2.0 login flow with `google-auth` ID token verification, automatic user provisioning, and internal JWT issuance.
- Google OAuth test page served via Django template with environment-injected client ID.
- Mandatory email verification with secure SHA-256 hashed tokens and 24-hour expiry.
- Token-based password reset with SHA-256 hashed tokens and 30-minute expiry; invalidates all active sessions on reset.
- Resend verification email endpoint with email enumeration prevention.
- Soft logout preserving session audit history (`is_active=False`).
- Custom `UserManager` for email-based user creation.
- `RegisterSerializer`, `LoginSerializer`, `EmailSerializer`, `PasswordResetConfirmSerializer`, `RefreshTokenSerializer`, and `GoogleLoginSerializer` with field-level and object-level validation.

#### Monitoring (`monitoring`)
- `Service` model with name, auto-generated slug (collision-resistant), description, status (`active`/`down`/`maintenance`), soft delete, and `created_by` foreign key with `PROTECT` on delete.
- `Log` model with structured fields: status (`success`/`warning`/`error`), severity (`low`/`medium`/`high`), HTTP status code (100–599 validated), response time in milliseconds, message, and JSON metadata.
- `LogViewSet` with create, list, and retrieve actions — update and delete intentionally blocked.
- Read/write serializer separation: `LogWriteSerializer` for ingestion, `LogReadSerializer` for API responses.
- Cursor-based pagination via `LogCursorPagination` for efficient time-series data traversal.
- Advanced filtering via `django-filter`: service, status, status code, time range (`created_after`/`created_before`), response time range (`min_response_time`/`max_response_time`), and case-insensitive message search.
- Ordering support on `created_at` and `response_time_ms` fields.

#### Alert Engine (`monitoring.services.alert_service`)
- Rule-based alert engine triggered asynchronously via Celery on log creation.
- Error detection rule — triggers on `error` log status or HTTP 5xx status codes.
- High latency detection rule — triggers when `response_time_ms` exceeds 1000ms threshold.
- Automatic severity classification: `critical` for HTTP 503, `high` for other 5xx codes, `medium`/`high` for latency buckets.
- Alert key generation with latency buckets (`medium`/`high`/`very_high`) for granular deduplication.
- `UniqueConstraint` on `(service, alert_type, alert_key)` for active alerts prevents duplicate incidents.
- 30-second cooldown window to prevent alert flooding.
- Atomic trigger count increment (`F('trigger_count') + 1`) on repeated alert matches.
- Row-level locking via `SELECT FOR UPDATE` to handle concurrent alert processing.
- `IntegrityError` fallback with recovery logic for race conditions.

#### Alert Management (`alerts`)
- `Alert` model with type (`error`/`downtime`/`high_latency`), severity (`low`/`medium`/`high`/`critical`), lifecycle status (`open`/`acknowledged`/`resolved`), trigger count, resolution notes, and timestamp tracking.
- `AlertViewSet` with create, list, retrieve, and custom `resolve` workflow action — generic update and delete intentionally blocked.
- Immutable incident record pattern — alerts are append-only with controlled state transitions.
- Default queryset filters to show only unresolved alerts (`open`/`acknowledged`) unless `status` query parameter is explicitly provided.
- Read/write/resolve serializer separation: `AlertWriteSerializer`, `AlertReadSerializer`, `AlertResolveSerializer`.
- Cursor-based pagination via `AlertCursorPagination`.
- Advanced filtering via `django-filter`: service, status, alert type, severity, created/triggered time ranges, trigger count range, and case-insensitive message search.
- Ordering support on `created_at`, `severity`, `trigger_count`, and `last_triggered_at`.

#### Notification Service (`alerts.services`)
- Provider-isolated notification orchestration with per-provider error handling — provider failures never interrupt alert processing.
- Email notification delivery with configurable `ALERT_EMAIL_RECIPIENTS`.
- Structured plain-text email body with alert ID, service name, type, severity, status, message, trigger count, and timestamps.
- HTML email template (`alert_created.html`) and plain-text fallback (`alert_created.txt`) for alert notifications.
- `EMAIL_NOTIFICATIONS_ENABLED` and `SLACK_NOTIFICATIONS_ENABLED` feature flags for toggling notification channels.
- Slack notification placeholder service with structured integration points for Incoming Webhooks.

#### Background Processing
- Celery worker configuration with Redis as broker and result backend.
- Celery Beat periodic task scheduling for all cleanup operations.
- `process_log_for_alerts_task` — asynchronous alert evaluation triggered via `transaction.on_commit()` after log creation.
- `dispatch_alert_notifications_task` — asynchronous notification dispatch triggered via `transaction.on_commit()` after alert creation/update.
- `cleanup_accounts` — hourly task: expired email verification tokens, expired password reset tokens, inactive sessions (90-day retention).
- `cleanup_monitoring` — daily at 3:00 AM: monitoring logs older than 120 days.
- `cleanup_alerts_task` — daily at 4:00 AM: resolved alerts older than 90 days.
- Exponential backoff with jitter retry strategy for `ConnectionError` and `DatabaseError`, max 5 retries, 300-second max backoff.
- Celery soft time limit (300s) and hard time limit (600s).

#### API Documentation
- OpenAPI 3.0 schema generation via `drf-spectacular`.
- Interactive Swagger UI at `/api/v1/docs/`.
- ReDoc documentation viewer at `/api/v1/docs/redoc/`.
- Raw OpenAPI JSON schema at `/api/v1/schema/`.
- Rich request/response examples via `@extend_schema` decorators on all endpoints.

#### Admin Interface
- Custom `UserAdmin` with search and filter by verification status.
- `ServiceAdmin` with bulk status actions (`active`/`down`/`maintenance`) and auto-assigned `created_by`.
- Read-only `LogAdmin` with formatted JSON metadata display — add, edit, and delete disabled.
- `AlertAdmin` with bulk lifecycle actions (`mark_open`/`mark_acknowledged`/`mark_resolved`), autocomplete fields, date hierarchy, fieldsets, and `list_select_related` optimization.

#### Infrastructure & Configuration
- Split settings architecture: `base.py`, `dev.py`, `prod.py`.
- Environment variable management via `django-environ` with automatic `.env.dev`/`.env.prod` file loading based on `DJANGO_SETTINGS_MODULE`.
- API versioning under `/api/v1/` namespace.
- PostgreSQL as primary database with `psycopg2-binary` adapter.
- ASGI and WSGI entry points.

#### Docker Support
- Docker support with production-grade `Dockerfile` (Python 3.13-slim, Gunicorn, non-root user, layer caching).
- Docker Compose development configuration (`docker-compose.dev.yml`) with hot-reload via volume mount.
- Docker Compose production configuration (`docker-compose.prod.yml`) with Gunicorn and baked-in image.
- PostgreSQL service (`postgres:16-alpine`) with persistent volume and `pg_isready` health check.
- Redis service (`redis:7-alpine`) with `redis-cli ping` health check.
- Celery Worker container with graceful shutdown (`stop_grace_period: 30s`).
- Celery Beat container with graceful shutdown (`stop_grace_period: 30s`).
- Health Check API endpoint (`GET /api/v1/health/`) with comprehensive subsystem verification.
- Docker health checks on all infrastructure containers (PostgreSQL, Redis, Django).
- Health monitoring service (`monitoring.services.health_service`) with application, database, Redis, Celery, and Celery Beat checks.
- Environment-based Docker configuration with `.env.dev` and `.env.prod` support.
- Production-ready Docker image with OCI labels, `collectstatic` at build time, and non-root `appuser`.
- `.dockerignore` to exclude `.git`, `venv`, `.env`, and IDE files from the build context.

#### Database Optimizations
- Composite indexes on `(service, status)`, `(service, created_at)`, `(created_by, status, is_deleted)` for monitoring queries.
- Composite indexes on `(service, status)`, `(service, alert_type)`, `(service, severity)`, `(status, last_triggered_at)` for alert queries.
- Partial indexes: `idx_error_logs` (error status only), `idx_active_alerts_per_service` (non-resolved only), `idx_active_ser_last_triggered` (non-resolved only).
- Conditional unique constraints: `unique_active_service_name_per_user`, `unique_active_service_slug_per_user`, `unique_active_alert_per_service_type_alert_key`.
- `select_related` on all ViewSet querysets to prevent N+1 queries.
- `select_for_update` for row-level locking in concurrent alert processing.
- Composite indexes on `(session_id, is_active)` and `(user, is_active)` for session lookups.

#### Documentation
- Comprehensive architecture diagrams.
- Database schema documentation.
- Request flow diagram.
- Swagger screenshots.
- Docker screenshots.
- API documentation screenshots.
- Postman collection and environment.
- Expanded README with project documentation.
- MIT License documentation.

### Security
- SHA-256 hashing for all verification, password reset, and refresh tokens before database storage.
- Refresh token validation via hash comparison against database-stored session record.
- Django PBKDF2 password hashing (default).
- Email enumeration prevention with generic responses on registration, verification resend, and password reset endpoints.
- IP-based rate limiting via `django-ratelimit` on all authentication endpoints: register (5/min), login (10/min), email verification (5/min), password reset (5/min), refresh (10/min), Google login (10/min).
- Global anonymous throttling at 100 requests/day via DRF `AnonRateThrottle`.
- Django's built-in password validators: similarity, minimum length, common password, numeric-only.
- CSRF middleware enabled.
- Production security hardening: `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_HSTS_SECONDS` (1 year), `SECURE_HSTS_INCLUDE_SUBDOMAINS`, `SECURE_HSTS_PRELOAD`, `SECURE_CONTENT_TYPE_NOSNIFF`, `X_FRAME_OPTIONS=DENY`.
- JWT signed with HS256 algorithm using Django `SECRET_KEY`.
- All secrets managed via environment variables — no hardcoded credentials.

### Performance
- Cursor-based pagination on both logs and alerts for scalable large-dataset traversal without offset performance degradation.
- `select_related` joins on all ViewSet querysets to eliminate N+1 query patterns.
- Atomic field updates via `F()` expressions for trigger count increments — avoids read-modify-write race conditions.
- `update_fields` parameter on model saves to minimize database write overhead.
- Row-level locking (`select_for_update`) scoped to individual alert processing transactions.
- Partial database indexes to accelerate filtered queries on active/error subsets.
- Asynchronous task processing via Celery offloads alert evaluation and notification dispatch from the request/response cycle.
- `transaction.on_commit()` ensures Celery tasks only execute after successful database commits, preventing race conditions.

### Fixed
- Race condition in concurrent alert creation resolved with `SELECT FOR UPDATE` row-level locking and `IntegrityError` recovery fallback.
- Email normalization (case-insensitive, trimmed) applied consistently across registration, login, verification resend, password reset, and Google OAuth flows to prevent duplicate accounts.
- `transaction.on_commit()` used for Celery task dispatch to prevent `DoesNotExist` errors when workers execute before transaction commit.
- Email verification endpoint (`verify-email`) now allows unauthenticated verification (`AllowAny`) so token links work without login.
- Docker health check failures caused by missing `wget` in slim Python image — replaced with built-in `urllib.request`.
- Container health status reporting — health endpoint returns HTTP 503 when any subsystem is unhealthy.
- Docker startup reliability — `depends_on` with `service_healthy` condition prevents premature service starts.

---

## [0.2.0] — 2026-07-18

### Added
- Alert notification dispatch system with email and Slack (placeholder) providers.
- HTML email template for alert notifications (`alert_created.html` and `alert_created.txt`).
- Production-ready `AlertViewSet` with custom `resolve` workflow action.
- `AlertAdmin` with bulk lifecycle actions (open/acknowledge/resolve), autocomplete fields, and date hierarchy.
- Feature flags for notification channels: `EMAIL_NOTIFICATIONS_ENABLED`, `SLACK_NOTIFICATIONS_ENABLED`.

### Changed
- Alert engine notification dispatch moved to Celery background tasks with `transaction.on_commit()` safety.
- Alert model field renamed from `alert_message` to `message` for consistency.
- Alerts app configuration standardized.

### Performance
- Optimized monitoring task database queries with `select_related("service")` on log fetch.
- Optimized ViewSet queryset with `select_related` to prevent N+1 queries.

### Fixed
- Removed unused import from monitoring URL configuration.

---

## [0.1.0] — 2026-07-15

### Added
- Initial project scaffold with Django 5.2.1 and Django REST Framework 3.16.0.
- Custom `User` model with email-based authentication.
- JWT authentication with `djangorestframework-simplejwt`.
- User registration, login, email verification, password reset, and token refresh endpoints.
- Google OAuth 2.0 login with `google-auth` and `django-allauth`.
- `Service` and `Log` models for monitoring.
- `LogViewSet` with create, list, and retrieve actions.
- `Alert` model with lifecycle management.
- Celery and Celery Beat integration with Redis.
- Automated cleanup tasks for expired tokens, inactive sessions, old logs, and resolved alerts.
- OpenAPI 3.0 documentation via `drf-spectacular` with Swagger UI and ReDoc.
- Django admin customization for users, services, logs, and alerts.
- Split settings for development and production environments.
- Environment variable management via `django-environ`.
- Structured logging framework with per-app loggers.

### Security
- SHA-256 token hashing for verification, reset, and refresh tokens.
- IP-based rate limiting on authentication endpoints via `django-ratelimit`.
- Production HTTPS/HSTS configuration.
- Email enumeration prevention on public auth endpoints.

### Fixed
- Email verification authentication configuration aligned with project requirements.
- Superuser creation constraints enforced in custom `UserManager`.
- Debug print statements replaced with structured logging across account lifecycle.
- Production email configuration simplified.

---

[Unreleased]: https://github.com/Him-Anshu26/ai-ops/compare/v2.1.0...HEAD
[2.1.0]: https://github.com/Him-Anshu26/ai-ops/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/Him-Anshu26/ai-ops/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/Him-Anshu26/ai-ops/compare/v0.2.0...v1.0.0
[0.2.0]: https://github.com/Him-Anshu26/ai-ops/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Him-Anshu26/ai-ops/releases/tag/v0.1.0
