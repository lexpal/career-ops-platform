# Career Operations Platform Plan

> Historical note: this planning document is preserved as an early snapshot. The canonical narrative is `docs/planning/master-narrative-plan.md`, and the accepted MVP architecture is `docs/decisions/2026-06-03-initial-architecture.md`. Older naming such as `backend/` may appear here.

## Summary

Build a personal job-search operations platform in this repo as a monorepo. The MVP will let you send job links, recruiter messages, or pasted job descriptions through Telegram, have a FastAPI backend process them with AI, store the structured result in PostgreSQL, sync a readable view to Google Sheets, and reply with a useful confirmation.

Conflict decisions from the summaries:

- Use Python + FastAPI, not TypeScript/Node, because summaries 2 and 3 are newer and more consistent.
- Use PostgreSQL from the start, not SQLite, because it is better aligned with the production-learning and portfolio goal.
- Use one monorepo initially, not separate repos, because this workspace is empty and the MVP benefits from simpler iteration.
- Treat Postgres as source of truth and Google Sheets as operational UI/reporting.
- Keep the bot thin; all business logic belongs in the backend.

## Key Implementation Changes

Create a monorepo structure:

- `/backend`: FastAPI app, API routes, services, database models, migrations, AI processing, Google Sheets sync.
- `/bot`: Telegram bot webhook or polling adapter that forwards messages to the backend.
- `/infrastructure`: Docker Compose, Caddy config, deployment notes, environment templates.
- `/docs`: architecture notes, operating guide, VPS setup checklist, roadmap.

Core stack:

- Backend: Python, FastAPI, SQLAlchemy, Alembic, Pydantic.
- Database: PostgreSQL.
- Bot: Telegram Bot API, thin input/response layer.
- AI: provider adapter service for extracting structured job data from URLs/messages/descriptions.
- Infrastructure: Docker Compose, Caddy, Hetzner VPS, Ubuntu 24.04, Tailscale for private access.
- Optional later: Redis queue, dashboard UI, Playwright scraping, observability stack.

Primary MVP flow:

1. User sends a job URL, recruiter message, or job description to Telegram.
2. Bot sends normalized input to FastAPI.
3. Backend creates a processing run.
4. Backend extracts or asks AI for structured job/application fields.
5. Backend deduplicates against existing applications.
6. Backend writes canonical data to Postgres.
7. Backend syncs a row/update to Google Sheets.
8. Bot replies with company, role, priority, suggested CV angle, and follow-up timing.

## Interfaces And Data Model

API endpoints:

- `POST /ingest/telegram`: receive bot payloads.
- `POST /applications`: create application manually.
- `GET /applications`: list applications with filters for status, company, priority, source.
- `GET /applications/{id}`: retrieve one application.
- `PATCH /applications/{id}`: update status, notes, priority, follow-up date.
- `POST /applications/{id}/sync`: re-sync one application to Google Sheets.
- `GET /health`: service health check.

Initial tables:

- `applications`: company, role, url, status, priority, source, salary, location, remote_type, cv_focus, next_action_date.
- `companies`: name, website, notes.
- `contacts`: recruiter/contact name, company, email/linkedin, notes.
- `notes`: application_id, note_type, body, created_at.
- `processing_runs`: input type, raw input, status, AI result, errors.
- `events`: application lifecycle events for history/auditability.

Google Sheets columns:

- Status
- Priority
- Company
- Role
- URL
- Source
- Contact
- Location
- Salary
- CV Focus
- Next Action Date
- Notes
- Last Synced

## Build Phases

### Phase 1: Local MVP

- Scaffold monorepo.
- Add FastAPI backend with health check.
- Add Postgres via Docker Compose.
- Add SQLAlchemy models and Alembic migrations.
- Add Telegram bot adapter.
- Implement manual/plain-text job ingestion.
- Add basic Google Sheets sync.
- Add `.env.example` and local setup docs.

### Phase 2: Useful Automation

- Add AI extraction for job descriptions and recruiter messages.
- Add duplicate detection by company, role, and URL.
- Add processing run history and error visibility.
- Add follow-up date suggestions.
- Add bot confirmations and simple commands: `/jobs`, `/followups`, `/status`.

### Phase 3: Production VPS

- Deploy to Hetzner VPS with Docker Compose.
- Put FastAPI behind Caddy HTTPS.
- Keep SSH, Postgres, admin tools private through Tailscale.
- Add backup notes for Postgres.
- Add simple deployment command: `git pull` then `docker compose up -d --build`.

### Phase 4: Portfolio-Quality Expansion

- Add Redis/background worker for retries and longer AI/scraping jobs.
- Add dashboard UI for pipeline, analytics, reminders, and recruiter CRM.
- Add Playwright-based page parsing where plain URL extraction is insufficient.
- Add observability: structured logs, metrics, error tracking, uptime checks.
- Add browser extension or email ingestion only after the core workflow is reliable.

## Test Plan

Backend tests:

- Health endpoint returns OK.
- Application create/list/update works.
- Telegram ingest accepts URL, pasted job description, and recruiter message.
- Duplicate detection prevents obvious repeated entries.
- Processing run records success and failure states.
- Google Sheets sync maps database fields to the expected columns.

Bot tests:

- Bot forwards messages without business logic.
- Bot formats success and error replies clearly.
- Commands return the expected filtered data.

Integration tests:

- Docker Compose starts backend and Postgres.
- Alembic migrations apply cleanly from empty database.
- Full ingest flow stores an application and creates a sync request.
- AI extraction can be mocked for deterministic test output.

Deployment checks:

- `GET /health` works locally and behind Caddy.
- Public exposure is limited to HTTPS.
- Postgres is not exposed publicly.
- Required secrets are documented in `.env.example`.

## Assumptions

- The project should optimize for practical personal usefulness first, then portfolio polish.
- The first implementation should stay simple: no Kubernetes, no microservices, no Terraform, no complex CI/CD.
- Hetzner VPS, Ubuntu 24.04, Docker Compose, Caddy, and Tailscale are the target infrastructure.
- The current completed infrastructure work includes SSH keys, non-root user, disabled root login, disabled password auth, and SSH aliases.
- AI should assist workflow extraction and prioritization, but the product should be framed as an operational workflow automation platform, not an "AI job app."
