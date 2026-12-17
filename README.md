# AI Mastery System (AMS)

**Product:** Personal AI learning, knowledge, research, engineering, agent and automation platform.  
**Current release:** MVP bootstrap 0.2.0  
**Deployment:** Local-first, Docker Compose, localhost-only.

## Start locally

1. Install Docker Desktop.
2. Copy `.env.example` to `.env`.
3. Change the example PostgreSQL password in `.env` and keep the DATABASE_URL password in sync.
4. Run `docker compose up --build -d`.
5. Open http://localhost:8000.

Stop with `docker compose down`. PostgreSQL data persists in the Docker volume `ams_postgres_data`; removing volumes is destructive.

## MVP capabilities

- Dashboard and navigation for all ten approved modules.
- **AI Academy:** starter curriculum, course catalogue, lesson reader and persisted lesson-completion progress.
- **Prompt Lab:** create, list, edit and delete reusable prompts.
- FastAPI REST API under `/api/v1` and interactive docs at `/docs`.
- PostgreSQL persistence and Docker Compose startup with database health dependency.
- Host binding to localhost; PostgreSQL has no published host port.

The starter AI Academy curriculum contains three beginner courses: AI Foundations; Working Effectively with AI; and Building Your Personal AI Workflow. AI Foundations is being expanded incrementally; it currently includes three additional bilingual lessons on context management, answer verification, and responsible AI use. Lesson additions are seeded idempotently on startup, so existing course data and progress are preserved. Localized lesson text is stored in a dedicated PostgreSQL table.

## API

- `GET /api/v1/health`
- `GET /api/v1/dashboard`
- `GET /api/v1/academy/courses?locale=en|ru`
- `GET /api/v1/academy/lessons/{id}?locale=en|ru`
- `GET /api/v1/academy/lessons/{lesson_id}`
- `PATCH /api/v1/academy/lessons/{lesson_id}/progress?completed=true|false`
- `GET /api/v1/prompts`
- `POST /api/v1/prompts`
- `PATCH /api/v1/prompts/{id}`
- `DELETE /api/v1/prompts/{id}`

## Approved architecture

Six layers, in order: Experience; Application; AI Integration; Agent & Workflow; Knowledge & Data; Infrastructure & Operations.

Ten modules, in order: AI Academy; Prompt Lab; Knowledge Hub; Model Intelligence; Development Studio; Agent Lab; Automation Center; Research Lab; Engineering Framework; AI Radar.

Names and order are preserved. Modules not yet implemented are shown as planned.

## Local-first and security

- Application binds to `127.0.0.1:8000` on the host; database has no published host port.
- Never put API keys, passwords, personal documents, or runtime data in Git.
- `.env` is ignored; `.env.example` contains placeholders only.
- This is a single-user local MVP, not a hardened multi-user production deployment.
- Cloud deployment and public/LAN exposure are out of scope.

## Stack

Python 3.12, FastAPI, SQLAlchemy 2, PostgreSQL 16, Docker Compose, vanilla HTML/CSS/JavaScript.

## Next slices

Knowledge Hub: personal notes and documents, categories/tags, search and persistent storage. Automated tests and CI; authentication before expanding exposure; Model Intelligence and server-side model gateway; agents and workflows with permission boundaries and human approval for consequential actions.
