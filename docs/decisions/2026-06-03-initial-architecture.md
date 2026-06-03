# Initial Architecture Decisions

Date: 2026-06-03

## Status

Accepted for MVP.

## Repository

Monorepo:

```text
career-ops-platform/
  api/
  bot/
  infrastructure/
  docs/
```

## Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Alembic

The FastAPI service lives in `api/`.

## Database

- PostgreSQL
- Source of truth

Google Sheets may be used as an operational UI or reporting layer, but it is not the canonical database.

## Bot

- Telegram
- Thin adapter only
- No business logic

The bot receives user input and returns responses. Core workflow logic belongs in the API.

## Infrastructure

- Docker Compose
- Local WSL2 development
- Hetzner VPS later
- Caddy later
- Tailscale later

## Deferred

- Kubernetes
- Terraform
- Redis
- React frontend
- Browser extension
- Email ingestion

## Reason

Focus on delivering a useful MVP quickly.

The MVP intentionally chooses FastAPI, PostgreSQL, Docker Compose, Telegram, and a monorepo so the project stays simple, observable, recoverable, secure, and incremental.
