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

The AI Academy curriculum contains five courses and 44 bilingual lessons: AI Foundations (9); Modern AI Tools and Models (11); A2 — Prompt Engineering (10); Working Effectively with AI (11); and Building Your Personal AI Workflow (3). A2 is a dedicated dual-track module: Stack A is the practical default, Stack B is a separately authored deep track, and the Academy supports A, B, AB, and BA modes; the recommended sequence is AB (A → B). The A2 course includes ten lessons in both Russian and English, with practical assignments, knowledge checks, acceptance criteria, and separately authored deep-track material. Existing Working Effectively with AI lessons remain a broader introductory course; A2 provides the complete focused Prompt Engineering sequence. AI Foundations contains nine lessons, including six bilingual additions covering context management, answer verification, responsible AI, core AI learning paradigms, training versus inference, and system evaluation. Modern AI Tools and Models contains eleven bilingual lessons: the introductory tool landscape, model selection and product features/integrations, plus eight expanded lessons on tool categories and products, assistant comparisons, AI research and source-grounded knowledge, coding environments, multimodal tools, automation and agents, model evaluation, and real-world tool-selection scenarios. Working Effectively with AI now contains eleven bilingual lessons, including eight additions on task specification, prompt patterns, context management, iterative refinement, structured outputs, complex problem solving, reusable workflows and prompt assets. All nine original starter lessons now have Russian translations; English remains the source text for those lessons. Course names and descriptions are localized as well. Lesson additions and translations are seeded idempotently on startup, preserving existing lesson progress. Localized lesson text is stored in a dedicated PostgreSQL table.

## Advanced content experience

The shared editorial engine supports bilingual learning callouts, local interactive flowcharts, generated lesson tables of contents, active-section navigation, reading progress and local reading-position restoration. A bilingual template library provides seven reusable structures: course, module, lesson, article, research brief, technical document and practical assignment. These features run in the browser without external diagram dependencies or database migrations. See [Advanced Content Experience](docs/CONTENT_EXPERIENCE.md) for supported Markdown syntax and verification guidance.

## Academy implementation note

The current MVP presents A2 as a dedicated Academy course entry because the existing persistence model supports courses and lessons but does not yet contain a separate LearningModule entity. The ten A2 lesson codes preserve the module structure without introducing a database migration or expanding the LMS scope. A future curriculum-model slice can place this content under a formal module entity without rewriting the lesson material.

## Tests

Run the curriculum structure and bilingual-content checks from the repository root with `python -m unittest discover -s tests`.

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

## Academy content status

- AI Foundations: 9 bilingual lessons.
- Modern AI Tools and Models: 11 bilingual lessons.
- A2 — Prompt Engineering: 10 bilingual lessons, with independent practical Stack A and deep Stack B content. The default learning sequence is AB.
- Working Effectively with AI: 11 bilingual lessons.
- Building Your Personal AI Workflow: 3 bilingual lessons.
- A2 uses the existing lesson-version mechanism: practical content is the foundation version and deep content is the advanced version. Progress is tracked separately by lesson version.
- New course lessons and translations are seeded idempotently at startup; existing lesson IDs and progress are preserved.

## Next slices

Knowledge Hub: personal notes and documents, categories/tags, search and persistent storage. Automated tests and CI; authentication before expanding exposure; Model Intelligence and server-side model gateway; agents and workflows with permission boundaries and human approval for consequential actions.
