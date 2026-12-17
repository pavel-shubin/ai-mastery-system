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

The AI Academy curriculum now contains four courses: AI Foundations; Modern AI Tools and Models; Working Effectively with AI; and Building Your Personal AI Workflow. The first three directions contain 31 bilingual lessons in total; the fourth starter course contains three bilingual lessons. Total: 34 lessons. AI Foundations contains nine lessons, including six bilingual additions covering context management, answer verification, responsible AI, core AI learning paradigms, training versus inference, and system evaluation. Modern AI Tools and Models contains eleven bilingual lessons: the introductory tool landscape, model selection and product features/integrations, plus eight expanded lessons on tool categories and products, assistant comparisons, AI research and source-grounded knowledge, coding environments, multimodal tools, automation and agents, model evaluation, and real-world tool-selection scenarios. Working Effectively with AI now contains eleven bilingual lessons, including eight additions on task specification, prompt patterns, context management, iterative refinement, structured outputs, complex problem solving, reusable workflows and prompt assets. All nine original starter lessons now have Russian translations; English remains the source text for those lessons. Course names and descriptions are localized as well. Lesson additions and translations are seeded idempotently on startup, preserving existing lesson progress. Localized lesson text is stored in a dedicated PostgreSQL table.

## API

- `GET /api/v1/health`
- `GET /api/v1/dashboard`
- `GET /api/v1/academy/courses?locale=en|ru` (localized course and lesson titles/descriptions)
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

## Academy content status\n\n- AI Foundations: 9 lessons; all available in English and Russian.\n- Modern AI Tools and Models: 11 lessons; all available in English and Russian, including practical exercises and a capstone project.\n- The remaining two starter courses retain their original nine lessons and include Russian translations.\n- Progress records remain attached to lesson IDs; adding translations does not reset progress.\n\n## Next slices

Knowledge Hub: personal notes and documents, categories/tags, search and persistent storage. Automated tests and CI; authentication before expanding exposure; Model Intelligence and server-side model gateway; agents and workflows with permission boundaries and human approval for consequential actions.
