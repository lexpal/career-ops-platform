# Agent Guidance

## Canonical Context

- Main narrative: `docs/planning/master-narrative-plan.md`
- MVP architecture ADR: `docs/decisions/2026-06-03-initial-architecture.md`
- Current WSL project path: `/home/lexpal/projects/career-ops-platform`

## Project Direction

This is a personal career operations platform. Optimize for useful MVP delivery first, portfolio polish second, and practical learning throughout.

Use these MVP defaults:

- Monorepo.
- FastAPI service in `api/`.
- PostgreSQL as the source of truth.
- Telegram bot as a thin adapter only.
- Docker Compose for local development.

## Boundaries

- Do not move business logic into `bot/`.
- Do not treat Google Sheets as the canonical database.
- Do not add Kubernetes, Terraform, Redis, a React frontend, a browser extension, or email ingestion until a later ADR changes the scope.
- Do not add production Caddy or Tailscale automation in the initial scaffold.

## Implementation Notes

- Prefer small, runnable changes.
- Keep docs aligned with the ADR when architecture decisions change.
- Save accepted implementation plans and architecture decisions under `docs/decisions/` using a dated filename.
- Add tests for behavior that can regress.
- Preserve historical planning docs unless the user asks for a rewrite.
