# Career Ops Platform — Master Project Plan

> Historical note: this planning document is preserved as an early snapshot. The canonical narrative is `docs/planning/master-narrative-plan.md`, and the accepted MVP architecture is `docs/decisions/2026-06-03-initial-architecture.md`. Older naming such as `backend/` may appear here.

## Goal

Build a personal operational platform to:

- Track job applications end-to-end
- Process recruiter messages and job links via phone or laptop
- Automate repetitive application workflows
- Organise interview preparation
- Serve as a real portfolio/learning project aligned with backend and platform engineering

Design principles:

```
Simple · Observable · Recoverable · Secure · Incremental
```

---

## High-Level Architecture

```
Android / Laptop
      ↓
Telegram Bot  (input layer)
      ↓  webhook
FastAPI Backend  (orchestration brain)
      ↓
SQLite → PostgreSQL  (source of truth)
      ↓
Google Sheets  (operational UI / reporting layer)
      ↓
Notifications / Analytics / AI Processing
```

Infrastructure:

```
Hetzner VPS
Ubuntu 24.04
Docker Compose
Caddy (reverse proxy)
Tailscale (private networking)
```

> Note: An early draft considered TypeScript/Node.js for the backend. Python with FastAPI is the consistent choice across all later planning — it better aligns with the AI/automation ecosystem and existing positioning.

---

## Repository Structure

Single monorepo for MVP momentum:

```
career-ops-platform/
├── backend/
├── bot/
├── infrastructure/
└── docs/
```

Separate repos can be introduced later if the project grows into a multi-team or public portfolio showcase. For now, one repo = faster iteration, simpler deployment.

---

## Main Components

### 1. Telegram Bot — Input Layer

Primary mobile interface. Stays thin — all business logic lives in the backend.

**Responsibilities:**
- Share job URLs from phone
- Forward recruiter messages
- Paste job descriptions
- Receive confirmations and structured results

**Example flow:**

```
Share LinkedIn job URL
  → Telegram bot
  → backend webhook
  → AI analysis
  → DB update
  → Google Sheets sync
  → confirmation message back to user
```

**Example bot response:**

```
✅ Added application
Company: Stripe
Priority: High
Suggested CV: Backend-heavy
Follow-up: 7 days
```

**Future commands:**

```
/jobs
/followups
/company stripe
/status interview
```

---

### 2. FastAPI Backend — Core Brain

Main orchestration layer. All business logic, automation, and integrations live here.

**Stack:**

```
Python
FastAPI
SQLAlchemy
Alembic (migrations)
OpenAI SDK
```

**Responsibilities:**
- Webhook handling (Telegram, future email/browser)
- Job parsing and AI analysis
- Duplicate detection
- Application state management
- Workflow processing with retries
- Google Sheets sync
- REST API for bot and future frontend
- Analytics and notifications

This component aligns directly with existing strengths in workflow orchestration, operational tooling, reliability, and failure handling.

---

### 3. Database Layer

**Recommended progression:**

```
Phase 1: SQLite  (simplest possible start)
Phase 2: PostgreSQL  (real production DB, better for learning and portfolio)
```

PostgreSQL is the target — it supports concurrent access, proper migrations, relations, analytics, and is far more relevant for interviews.

**Key tables:**

```
applications
companies
contacts
processing_runs
events
notes
```

> Architectural principle: **Database = source of truth. Google Sheets = presentation/reporting layer only.**
> This avoids spreadsheet limitations, concurrency problems, and weak history tracking.

---

### 4. Google Sheets Integration

Purpose: human-friendly operational dashboard accessible from phone and laptop.

**Use cases:**
- Quick status checks and edits
- Filtering and sorting applications
- Follow-up tracking
- Reporting overview

**Main tracker columns:**

| Column | Purpose |
|---|---|
| Status | Current application state |
| Company | Employer name |
| Role | Job title |
| Priority | High / Medium / Low |
| Source | LinkedIn, referral, direct, etc. |
| Contact | Recruiter name/email |
| Notes | Free-form |
| Story Focus | Interview narrative angle |
| Next Action Date | Follow-up trigger |

---

### 5. AI Processing Layer

Inputs accepted:
- Job URLs
- Recruiter messages
- Job descriptions (pasted text)
- Emails (future)

Outputs produced:
- Structured job metadata (company, role, salary, stack, location)
- Suggested CV version
- Priority score
- Follow-up timing recommendation
- Interview story suggestions

**Future capabilities:**
- Tailored reply generation
- Interview prep generation
- Salary estimation
- Red flag detection
- Skill gap analysis

---

### 6. Infrastructure

**VPS:**

| Spec | Value |
|---|---|
| Provider | Hetzner Cloud |
| OS | Ubuntu 24.04 LTS |
| Size | CX22 — 2 vCPU, 4 GB RAM, 40 GB SSD |
| Cost | ~€5–8/month |
| Location | Nuremberg |

Sufficient to run: API, bot, database, monitoring, and additional personal projects.

**Docker Compose services:**

```
api
bot
postgres
caddy
redis  (optional, Phase 2+)
```

**Deployment model:**

```bash
git pull
docker compose up -d --build
```

---

### 7. Reverse Proxy — Caddy

Chosen over nginx and Traefik for initial setup.

**Reasons:**
- Automatic HTTPS / TLS
- Simpler configuration
- Easier learning curve for a single-VPS setup

Future migration path if needed: Traefik → K3s/Kubernetes.

---

### 8. Private Networking — Tailscale

Provides secure private access to:
- VPS
- PostgreSQL
- Admin dashboards
- Monitoring tools

Without exposing any internal ports publicly.

---

### 9. Security Model

**Publicly exposed:**
- HTTPS reverse proxy only (Caddy)

**Private / internal only (via Tailscale):**
- SSH
- Database
- Admin dashboards
- Monitoring

**Security stack:**
- SSH keys only (password auth disabled)
- Root SSH login disabled
- Non-root sudo user (`lex`)
- Docker isolation
- UFW firewall
- HTTPS everywhere

---

## Infrastructure Already Completed ✅

```
WSL2 Ubuntu setup
SSH key generation (WSL2)
Hetzner VPS provisioned (CX22, Nuremberg)
Non-root sudo user created
Root SSH login disabled
Password authentication disabled
SSH config aliases configured
Hardened SSH baseline established
```

A real personal cloud sandbox is already in place — this is a strong foundation.

---

## Phased Roadmap

### Phase 1 — MVP

**Goal:** Get something genuinely useful running.

**Deploy:**
- VPS + Docker Compose + Caddy
- FastAPI backend
- Telegram bot
- SQLite database
- Google Sheets sync

**Features:**
- Add job via Telegram (URL or paste)
- AI extraction of structured job data
- Automatic tracker update in Google Sheets
- Confirmation message back to user

---

### Phase 2 — Reliability & Scale

**Add:**
- Migrate SQLite → PostgreSQL
- Alembic migrations
- Redis queue for async workers
- Retry logic and failure handling
- Deduplication
- Interview prep generation
- Tailscale setup

---

### Phase 3 — Observability & Automation

**Add:**
- Monitoring / metrics stack
- Logging and alerting
- Analytics dashboard
- Recruiter CRM module
- Browser extension (job capture)
- Email ingestion
- GitHub Actions CI/CD
- Backups

---

### Phase 4 — Extended Platform (Long-term)

**Add:**
- React/web dashboard UI
- Embeddings + semantic search
- Multi-source automation agents
- CV generation pipeline
- Advanced AI workflows
- Playwright-based scraping

---

## Engineering & Learning Value

This project naturally teaches:

- Linux administration and server management
- SSH, TLS, HTTPS, firewalls
- Docker and Docker Compose
- Reverse proxies
- FastAPI and async Python
- PostgreSQL and SQL
- Event-driven architecture
- Queue systems and retries
- Observability and monitoring
- Workflow orchestration
- AI API integration
- Deployment and CI/CD
- Infrastructure ownership

All of these map directly onto backend, reliability, and platform engineering interview positioning.

---

## Core Philosophy

```
First make it WORK.
Then make it GOOD.
Then make it BIG.
```

Avoid:
- Premature microservices
- Kubernetes before it's needed
- Overengineering at MVP stage
- "AI agent framework" hype over solid fundamentals

Focus on:
- Reliable workflows
- Operational clarity
- Strong foundations
- Practical, incremental progress
- Long-term extensibility
