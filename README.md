# Career Ops Platform

A personal career operations platform built with FastAPI, PostgreSQL, Docker, and Telegram.

The project should be useful first, portfolio-worthy second, and educational throughout.

## Planned Capabilities

- Job application tracking
- Recruiter CRM
- AI-assisted job analysis
- Google Sheets synchronization
- Secure VPS deployment
- Event-driven workflow automation

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker Compose
- Telegram Bot API

## Canonical Docs

- [Master narrative plan](docs/planning/master-narrative-plan.md)
- [Initial architecture ADR](docs/decisions/2026-06-03-initial-architecture.md)

## Services

- `api/`: FastAPI service and future workflow orchestration.
- `bot/`: thin Telegram adapter; no business logic.
- `db`: PostgreSQL source of truth, provided by Docker Compose.
- `infrastructure/`: local and future deployment notes.

## Local Development

Requirements:

- WSL2
- Docker Compose

Create a local environment file:

```sh
cp .env.example .env
```

Start the local stack:

```sh
docker compose up --build
```

Check the API:

```sh
curl http://localhost:8000/health
```

Expected response:

```json
{"status":"ok","service":"career-ops-api"}
```

## Python Development

For local API work:

```sh
cd api
python -m venv .venv
. .venv/bin/activate
pip install -e ".[test]"
pytest
```

## Current Scope

This scaffold intentionally excludes Kubernetes, Terraform, Redis, a frontend, browser extension, email ingestion, production Caddy config, and Tailscale automation.
