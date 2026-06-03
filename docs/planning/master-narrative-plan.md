# Career Operations Platform - Master Narrative Plan

## Purpose

This project is a personal job-search operations platform. It is meant to be useful first, portfolio-worthy second, and educational all the way through.

The platform should help with the real workflow of looking for work:

- Track job applications end to end.
- Capture job links, recruiter messages, and pasted job descriptions from phone or laptop.
- Store company, recruiter, interview, and follow-up notes.
- Analyze job descriptions with AI.
- Sync a human-friendly tracker to Google Sheets.
- Grow into a secure personal automation sandbox hosted on a small VPS.

The key idea is not "another job tracker" and not an "AI job app." The better framing is:

```text
Personal career operations platform
```

That framing matters because the strongest learning value is in workflow orchestration, reliability, integrations, recoverability, observability, and practical infrastructure ownership.

## Guiding Philosophy

The project should evolve in this order:

```text
First make it WORK.
Then make it GOOD.
Then make it BIG.
```

Design principles:

```text
Simple
Observable
Recoverable
Secure
Incremental
```

Avoid in the early version:

- Premature microservices.
- Kubernetes before it is useful.
- Terraform before there is enough infrastructure to justify it.
- AI agent framework complexity.
- Serverless-first architecture for stateful workflows.
- Making Google Sheets the database.

Prefer:

- A small number of boring, reliable services.
- Clear source-of-truth ownership.
- Docker Compose over cloud complexity.
- Event-driven capture through Telegram instead of cron polling.
- Strong logs, failure records, and retry paths.
- Features that directly help the job-search workflow.

## Final Architecture Decisions

The source summaries contained a few conflicting paths. These are the decisions this plan uses.

| Topic | Decision | Reason |
|---|---|---|
| Backend language | Python | Better fit for FastAPI, AI tooling, automation, and current plan consistency. |
| Backend framework | FastAPI | Simple, modern, typed API layer with good docs and async support. |
| Database | PostgreSQL from the start | Avoids a SQLite-to-Postgres migration and supports production-like learning. |
| Repository shape | One monorepo initially | Faster iteration, simpler deployment, easier MVP momentum. |
| Sheets role | Presentation/reporting layer | Postgres remains the source of truth. |
| Bot role | Thin input layer | Business logic belongs in the backend. |
| Hosting model | VPS + Docker Compose | Best balance of cost, learning value, and operational realism. |
| Reverse proxy | Caddy | Simple automatic HTTPS for a small VPS. |
| Private access | Tailscale | Keeps admin surfaces private without exposing internal ports. |

## High-Level Architecture

```mermaid
flowchart TD
    User["Phone or laptop"] --> Telegram["Telegram Bot"]
    Telegram --> Webhook["FastAPI webhook"]
    Webhook --> Backend["FastAPI backend"]
    Backend --> AI["AI processing service"]
    Backend --> DB[("PostgreSQL")]
    Backend --> Sheets["Google Sheets sync"]
    Backend --> Notifications["Bot confirmations and reminders"]
    Sheets --> User
    Notifications --> User
```

The main capture path is event-driven:

```text
User action
  -> Telegram message
  -> Backend processing
  -> Database write
  -> Google Sheets sync
  -> Confirmation back to user
```

This avoids wasteful polling and keeps the system responsive.

## User Workflow

The first useful workflow should feel like this:

```text
Share LinkedIn job URL
  -> Telegram bot receives it
  -> Backend extracts job data
  -> AI suggests priority, CV focus, and follow-up timing
  -> Postgres stores the canonical application record
  -> Google Sheets gets a clean tracker row
  -> Telegram replies with the structured result
```

Example bot confirmation:

```text
Added application
Company: Stripe
Role: Backend Engineer
Priority: High
Suggested CV: Backend-heavy
Follow-up: 7 days
```

Future commands:

```text
/jobs
/followups
/company stripe
/status interview
```

## Repository Structure

Use a single monorepo for the MVP:

```text
career-ops-platform/
  api/
  bot/
  infrastructure/
  docs/
```

Purpose of each area:

- `api/`: FastAPI app, API routes, services, database models, migrations, AI processing, Google Sheets sync.
- `bot/`: Telegram bot adapter that forwards messages to the API and returns responses.
- `infrastructure/`: Docker Compose, Caddy config, deployment notes, environment templates.
- `docs/`: plans, architecture notes, operating guide, VPS checklist, roadmap.

Separate repositories can come later if the project becomes a public multi-part portfolio. For now, one repo keeps iteration and deployment simpler.

## Main Components

### Telegram Bot

The bot is the fast mobile input layer. It should stay thin.

Responsibilities:

- Receive job URLs shared from phone or laptop.
- Receive pasted job descriptions.
- Receive forwarded recruiter messages.
- Send input to the backend.
- Return confirmation, errors, and simple query results.

Non-responsibilities:

- No core business logic.
- No database ownership.
- No AI prompt ownership beyond forwarding context.

The bot should be replaceable later by a web UI, browser extension, email ingestion, or another capture channel.

### FastAPI Backend

The backend is the orchestration brain.

Core stack:

```text
Python
FastAPI
Pydantic
SQLAlchemy
Alembic
PostgreSQL
OpenAI SDK or compatible AI provider adapter
```

Responsibilities:

- Telegram webhook handling.
- Manual application creation and updates.
- Job text and URL ingestion.
- AI extraction and normalization.
- Duplicate detection.
- Application state management.
- Notes and event history.
- Google Sheets sync.
- Retry and failure recording.
- REST API for future frontend.

The backend should be designed around clear workflow records, not hidden side effects. If processing fails, the system should know what input failed, why it failed, and whether it can be retried.

### PostgreSQL Database

Postgres is the source of truth.

Initial tables:

- `applications`: canonical job application records.
- `companies`: company profile and notes.
- `contacts`: recruiters and hiring contacts.
- `notes`: application, company, interview, or recruiter notes.
- `processing_runs`: raw input, normalized output, status, and error detail.
- `events`: application lifecycle history.

The database should support:

- Reliable state transitions.
- Later analytics.
- Deduplication.
- Search and filtering.
- Future dashboard use.
- Interview and recruiter history.

Google Sheets should never be the only place important state exists.

### Google Sheets

Google Sheets is the operational UI and reporting layer.

It is valuable because it is:

- Familiar.
- Mobile-friendly.
- Easy to filter and edit.
- Good enough for an MVP dashboard.
- Useful before a custom React dashboard exists.

Suggested tracker columns:

| Column | Purpose |
|---|---|
| Status | Current application state |
| Priority | High, medium, low, or equivalent |
| Company | Employer name |
| Role | Job title |
| URL | Original job link |
| Source | LinkedIn, referral, recruiter, direct, other |
| Contact | Recruiter or hiring contact |
| Location | Location or remote/hybrid detail |
| Salary | Salary range if known |
| CV Focus | Suggested resume angle |
| Next Action Date | Follow-up date |
| Notes | Human-readable notes |
| Last Synced | Sync timestamp |

Sheets should be easy to regenerate from Postgres if needed.

### AI Processing Layer

The AI layer should assist workflow extraction and decision support.

Inputs:

- Job URLs.
- Job descriptions.
- Recruiter messages.
- Pasted text.
- Emails later.

Outputs:

- Company.
- Role.
- Location.
- Salary.
- Seniority.
- Tech stack.
- Priority.
- Suggested CV focus.
- Suggested interview story angle.
- Follow-up timing.
- Red flags or missing information.

Keep AI behind a provider adapter so the project can switch between OpenAI, local models, or another provider later without rewriting the application workflow.

AI should not be trusted as the only source of state. Store the raw input, structured output, processing status, and enough metadata to debug bad extractions.

## API Shape

Initial API endpoints:

- `GET /health`: service health check.
- `POST /ingest/telegram`: receive bot payloads.
- `POST /applications`: create an application manually.
- `GET /applications`: list applications with filters.
- `GET /applications/{id}`: retrieve one application.
- `PATCH /applications/{id}`: update status, notes, priority, or follow-up date.
- `POST /applications/{id}/sync`: re-sync one application to Google Sheets.

The API should be usable by the Telegram bot first and by a future web dashboard later.

## Infrastructure

Target hosting:

| Area | Choice |
|---|---|
| Provider | Hetzner Cloud |
| Region | Nuremberg |
| OS | Ubuntu 24.04 LTS |
| Server class | CX22 or equivalent |
| Architecture | x86 AMD |
| Expected cost | Around EUR 5-10/month depending on VAT and plan |

Target runtime:

```text
Docker Compose
Caddy
PostgreSQL
FastAPI API service
Telegram bot
Optional Redis later
```

Planned Compose services:

```text
api
bot
postgres
caddy
redis optional
```

Deployment model:

```bash
git pull
docker compose up -d --build
```

This is intentionally simple. The goal is production-like learning without adding distributed-systems complexity before the product needs it.

## Reverse Proxy And Networking

Caddy is the initial reverse proxy.

Reasons:

- Automatic HTTPS.
- Simple configuration.
- Good fit for one VPS.
- Lower operational friction than nginx or Traefik for this stage.

Public exposure should be minimal:

```text
Public internet
  -> Caddy HTTPS
  -> FastAPI webhook/API routes that must be public
```

Private/internal access should go through Tailscale:

```text
Laptop or phone
  -> Tailscale
  -> VPS private services
```

Internal-only services:

- SSH.
- PostgreSQL.
- Admin dashboards.
- Monitoring.
- Any future private tooling.

## Security Model

Security is part of the point of the project. The platform is a private operational system and a learning sandbox, so the baseline should be conservative.

Already completed or planned baseline:

- WSL2 Ubuntu local setup.
- SSH key generation.
- Hetzner VPS access.
- Non-root sudo user, currently `lex`.
- Root SSH login disabled.
- Password authentication disabled.
- SSH config aliases.
- Hardened SSH baseline.

Server SSH settings:

```text
PasswordAuthentication no
PermitRootLogin no
```

Recommended long-term key setup:

```text
Mac key
WSL key
Optional backup key
```

Public services:

- Caddy on HTTPS.
- Only endpoints that must be reachable from Telegram or the future frontend.

Private services:

- Postgres.
- SSH.
- Admin UIs.
- Monitoring.
- Internal dashboards.

Additional security tasks:

- Add firewall rules with only required ports open.
- Keep secrets in environment variables, not committed files.
- Provide `.env.example` with names only.
- Rotate tokens if they are ever exposed.
- Back up Postgres before larger migrations.
- Keep Caddy and containers updated.

## Roadmap

### Phase 1: Local MVP

Goal: make the system useful locally.

Build:

- Monorepo skeleton.
- FastAPI API service.
- Health endpoint.
- PostgreSQL through Docker Compose.
- SQLAlchemy models.
- Alembic migrations.
- Telegram bot adapter.
- Plain-text and URL ingestion.
- Basic AI extraction with mockable provider adapter.
- Google Sheets sync.
- `.env.example`.
- Local setup guide.

Success looks like:

```text
Send job text to Telegram
  -> application appears in Postgres
  -> row appears in Google Sheets
  -> bot replies with a useful summary
```

### Phase 2: Useful Automation

Goal: make the workflow genuinely helpful.

Add:

- Better AI extraction for recruiter messages and job descriptions.
- Duplicate detection by company, role, and URL.
- Processing run history.
- Retryable failure states.
- Follow-up date suggestions.
- Bot commands for `/jobs`, `/followups`, and `/status`.
- Interview prep notes.
- Priority scoring.

### Phase 3: Production VPS

Goal: run it as a real personal service.

Add:

- Deployment to Hetzner VPS.
- Docker Compose production file or profile.
- Caddy HTTPS.
- Tailscale private access.
- Postgres backup notes.
- Basic structured logs.
- Health checks.
- Minimal deployment runbook.

### Phase 4: Portfolio-Quality Expansion

Goal: turn it into a polished engineering story.

Add:

- Redis or another background worker queue.
- Retry dashboards or processing status views.
- React dashboard for pipeline and analytics.
- Recruiter CRM module.
- Browser extension capture.
- Email ingestion.
- Playwright-based parsing for difficult job pages.
- Observability stack.
- GitHub Actions checks and deployment assist.

### Phase 5: Advanced Career Platform

Goal: add sophisticated capabilities only after the core is reliable.

Possible additions:

- CV generation pipeline.
- Tailored cover letter or recruiter reply generation.
- Embeddings and semantic search across applications and notes.
- Skill gap analysis.
- Salary normalization.
- Red flag detection.
- Interview story library.
- Multi-source automation agents.

## Testing And Verification

Backend tests:

- Health endpoint returns OK.
- Application create, list, retrieve, and update work.
- Telegram ingest accepts URL, text, and recruiter-message style input.
- AI extraction can be mocked.
- Duplicate detection prevents obvious repeated applications.
- Processing runs record success and failure states.
- Google Sheets sync maps fields to expected columns.

Bot tests:

- Bot forwards payloads to the API.
- Bot does not own business logic.
- Bot formats success replies clearly.
- Bot formats recoverable errors clearly.
- Commands return expected filtered data.

Integration tests:

- Docker Compose starts API and Postgres.
- Alembic migrations apply from an empty database.
- Full ingest flow creates an application.
- Sheet sync can be tested with a fake adapter.

Deployment checks:

- `GET /health` works locally.
- `GET /health` works behind Caddy.
- Postgres is not publicly reachable.
- Required environment variables are documented.
- Secrets are not committed.

## Learning Value

This project naturally teaches practical engineering skills:

- Linux administration.
- SSH hardening.
- Docker and Docker Compose.
- Reverse proxies.
- HTTPS and TLS.
- Networking and private access.
- FastAPI and async Python.
- SQLAlchemy and Alembic.
- PostgreSQL.
- API design.
- Telegram bot integration.
- AI API integration.
- Workflow orchestration.
- Event-driven systems.
- Queues and retries.
- Observability.
- Backups and recovery.
- Deployment.
- Production ownership.

These map strongly to backend, reliability, and platform engineering interview stories.

## Portfolio Framing

The best public framing is:

```text
Operational workflow automation platform for personal career management
```

Better than:

```text
AI job tracker
```

The stronger story is that this project shows:

- Real infrastructure ownership.
- Secure deployment on a VPS.
- Event-driven capture.
- Reliable workflow processing.
- Human-in-the-loop operational UI.
- AI as a practical assistant, not a gimmick.
- Clear separation between source of truth and reporting layer.
- Gradual evolution from useful personal tool to portfolio-grade platform.

## Long-Term Vision

Over time, this can become a personal engineering platform:

- Job-search command center.
- Recruiter CRM.
- Interview prep system.
- CV tailoring assistant.
- Application analytics dashboard.
- Private automation sandbox.
- Portfolio project for backend/platform interviews.
- Foundation for future internal tools.

The project is intentionally small enough to build, but broad enough to demonstrate real engineering judgment.

## Source Documents

This plan consolidates:

- `summary1.txt.txt`
- `summary2.txt.txt`
- `summary3.txt.txt`
- `docs/project-plan.md`

Where the sources conflicted, this document follows the newer and more internally consistent project direction already captured in `docs/project-plan.md`.
