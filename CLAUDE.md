# Claude Guidance

Use `AGENTS.md` as the canonical agent guidance file.

Start with:

- `docs/planning/master-narrative-plan.md`
- `docs/decisions/2026-06-03-initial-architecture.md`

The accepted MVP architecture uses `api/` for the FastAPI service, PostgreSQL as the source of truth, Docker Compose for local development, and a thin Telegram bot adapter.
