# Database-Backed Applications Slice

Date: 2026-06-04

## Status

Accepted for MVP implementation.

## Decision

Add the next backend slice only:

- Structured API config loading from environment variables.
- SQLAlchemy engine and session management.
- Alembic migration setup.
- PostgreSQL-backed `applications` table.
- API endpoints for application health, database health, application creation, and application listing.

## API

- `GET /health`: API health only.
- `GET /health/db`: PostgreSQL connectivity check.
- `POST /applications`: create an application with `company`, `role`, `url`, and `status`.
- `GET /applications`: list created applications by ascending ID.

## Application Model

- `id`
- `company`
- `role`
- `url`
- `status`
- `created_at`
- `updated_at`

## Local Migration Behavior

For the local MVP, the API container may run `alembic upgrade head` on startup before starting Uvicorn.

Production deployment may later run migrations as a separate release step instead of API startup.

## Deferred

- AI
- Google Sheets
- Auth
- Redis
- Frontend
- Production deployment
- Caddy automation
- Tailscale automation
- Browser extension
- Email ingestion

## Reason

This slice creates the first real source-of-truth workflow surface while keeping the system small, runnable, and aligned with the MVP architecture.
