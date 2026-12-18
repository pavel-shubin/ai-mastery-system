# AMS Architecture 1.0.0 — Data Ownership and Lifecycle Matrix

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED OWNERSHIP PRINCIPLES — TARGET SCHEMA / MIGRATION OPEN  
**Gap:** GAP-034  
**Decision basis:** Approved Data & API package: PostgreSQL, pgvector, Object Storage, REST/OpenAPI, Pydantic. The entity groups and ownership boundaries below are proposed decompositions, not approved physical schemas.

## 1. Data governance rules

1. Every domain entity has exactly one authoritative writer.
2. Consumers use owner APIs, published events, or explicitly approved read models; they do not write another module's tables.
3. Platform services own identity, secrets references, jobs/events, and audit/operational records.
4. Object bytes are stored through the Storage Service; PostgreSQL holds authoritative metadata and references.
5. Data classification, retention, deletion, export, backup, and restore are part of the entity contract.
6. A database FK can enforce referential integrity but does not transfer write ownership.
7. Current MVP single-owner/local deployment is not evidence of multi-user isolation. Future multi-user use requires explicit ownership/tenant boundaries.

## 2. Domain ownership matrix

| Domain / entity family | Authoritative owner | Write authority | Read consumers | Storage class | Lifecycle responsibility |
|---|---|---|---|---|---|
| User, role, permission, session | Identity & Access platform | Identity service only | All modules via identity contract | PostgreSQL; secret/token material protected separately | Account lifecycle, session expiry/revocation, role review, deletion/export. |
| Curriculum, learning track, course, learning module, lesson, translations, learning path, progress, exercise/submission, assessment/question/attempt, skill/user-skill, recommendation, Mentor conversation/message | M1 AI Academy | AI Academy service | Experience, Prompt Lab, Knowledge Hub, Model Gateway (Mentor), Research Lab | PostgreSQL; attachments/media via object store | Curriculum versioning, independent UI/content locale settings, progress/attempt retention, submissions, competency evidence, mentor context and user export. |
| Prompt, prompt version, prompt evaluation | M2 Prompt Lab | Prompt Lab service | Agent Lab, Development Studio, Research Lab | PostgreSQL; attachments via object store | Version history, archive, evaluation retention, user deletion/export. |
| Knowledge item, source, collection, embedding metadata | M3 Knowledge Hub | Knowledge Hub service | All modules through retrieval contract | PostgreSQL + pgvector; source binaries in object store | Provenance, re-indexing, retention, deletion and source revocation. |
| Model/provider catalogue and capability snapshot | M4 Model Intelligence | Model Intelligence service | Model Gateway, Research Lab, AI Radar | PostgreSQL | Source attribution, freshness, refresh and stale-record policy. |
| Provider configuration and credential reference | Model Gateway / Secrets platform | Restricted platform service | Model Gateway only; no direct module reads of secret values | Secret manager or protected local secret injection; metadata in PostgreSQL | Rotation, revocation, provider disablement, access audit. |
| Development project, workspace metadata, run and artifact reference | M5 Development Studio | Development Studio service | Agent Lab, Engineering Framework | PostgreSQL metadata; workspace/artifact bytes via scoped storage | Workspace cleanup, artifact retention, run logs and export. |
| Agent definition, version, tool grant, run, approval reference | M6 Agent Lab | Agent Lab service; approval service owns approval records | Automation Center, authorized operators | PostgreSQL; run output references object storage | Versioning, run retention, grant revocation, approval audit and deletion policy. |
| Workflow definition, trigger, schedule, run state | M7 Automation Center | Automation Center service | Agent Lab, authorized operators | PostgreSQL; event/job records platform-owned | Schedule lifecycle, run retention, cancellation and retry policy. |
| Research project, evidence record, synthesis, review | M8 Research Lab | Research Lab service | Knowledge Hub (approved outputs), AI Radar | PostgreSQL; evidence attachments in object store | Source provenance, review status, retention and export. |
| Standard, template, specification, validation report | M9 Engineering Framework | Engineering Framework service | All modules through versioned published artifacts | Git/Markdown for canonical authored artifacts; PostgreSQL metadata/index | Version control, approval status, deprecation and archival. |
| Intelligence item, source, monitoring rule, digest | M10 AI Radar | AI Radar service | Research Lab, Model Intelligence | PostgreSQL; captured source artifacts via Knowledge Hub | Freshness, source attribution, deduplication, retention and review. |
| Job envelope, attempt, schedule execution, dead-letter record | Job/Event platform service | Job/Event service only | Owning module via service contract | PostgreSQL or selected durable queue; implementation TBD | Retry limits, dead-letter review, TTL, replay and deletion. |
| Event envelope/outbox/inbox/delivery cursor | Event platform service with producer-owned outbox | Producer owns outbox row; event service owns delivery state | Authorized subscribers | PostgreSQL / broker; implementation TBD | Delivery, deduplication, retention, replay and schema migration. |
| Audit event, security decision, correlation record | Security/Operations platform | Audit service only; append-only interface | Restricted operators/security role | PostgreSQL or append-only protected store | Integrity, retention, export, restricted deletion and incident hold. |
| Operational metric/log/trace | Operations platform | Observability agents/services | Restricted operators | Local observability backend; exact product TBD | Retention, redaction, rotation, resource limits and deletion. |
| Binary object and object metadata | Storage Service platform | Storage Service enforces owner and policy | Owner module via scoped object reference | Object Storage; metadata/index in PostgreSQL | Integrity, versioning, retention, legal hold, deletion and backup. |

## 3. Minimum entity metadata

Domain entities should carry (where applicable):
- Stable identifier and schema version.
- Owning module and owner reference.
- Created/updated timestamps and actor/workload identity.
- Classification/sensitivity label.
- Source/provenance and correlation reference.
- Lifecycle state (active, archived, deleted, expired).
- Retention/deletion policy identifier.
- Tenant/user ownership reference when multi-user is enabled.
- Optimistic concurrency/version token for mutable records.

Do not add every field indiscriminately; the owner module defines the schema and justifies each field.

## 4. Storage class and access boundaries

| Class | Examples | Access rule | Backup rule |
|---|---|---|---|
| Relational domain data | Users, prompts, courses, workflows, research metadata | Owner module service only | Consistent PostgreSQL backup and restore test. |
| Vector/index data | Embeddings and retrieval metadata | Knowledge Hub service only | Rebuildable from source where possible; backup policy explicitly defined. |
| Binary/object data | Documents, attachments, generated artifacts | Short-lived scoped object reference via Storage Service | Integrity-checked backup; encrypt off-host copies. |
| Secrets | Provider keys, OAuth tokens, signing keys | Specific workload/service only | Exclude from ordinary data backups; recover via secret manager/controlled re-provisioning. |
| Audit/operational data | Security decisions, logs, metrics, traces | Restricted operator roles | Retention and tamper-resistance policy; secrets redacted. |
| Canonical specifications | ADRs, requirements, standards | Git review and branch protections | Git history plus repository backup; user data never embedded in public repo. |

## 5. Current MVP implementation boundary

The current MVP physically stores prompts, courses, lessons, translations, lesson variants, and progress in PostgreSQL. It does not yet implement the proposed ownership service boundaries, user identity tables, pgvector workflows, or object-storage adapter. This is an implementation gap to track, not an assertion that the future services already exist.

## 6. Acceptance and verification

- Every physical table has an authoritative module/platform owner.
- No module writes another module's domain tables.
- Foreign keys and delete behavior match lifecycle policies.
- User/tenant ownership and authorization are explicit before multi-user access.
- Classification, retention, export, and deletion behavior are specified for each sensitive domain.
- Storage objects cannot be fetched without owner authorization and a scoped reference.
- Backup/restore preserves relational integrity and object references.

**Disposition:** Ownership and lifecycle proposal is now reviewable. GAP-034 remains OPEN until physical schema mapping, platform ownership approval, and cross-module access tests are complete.

### M1 Academy schema source

The detailed Academy 1.0 proposal identifies Curriculum, LearningTrack, Course/Translation, LearningModule, Lesson/Translation, Exercise/Translation, Assessment/Question/Translation, UserLearningProgress, ExerciseSubmission, AssessmentAttempt, Skill/UserSkill, LearningRecommendation, MentorConversation and MentorMessage. See [AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md](AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md). The current MVP implements only a subset of these entities.


## 7. Current physical MVP schema — verified from app/models.py

The following table inventory is verified against the canonical main branch's SQLAlchemy models. It describes the delivered MVP, not the full target Academy/AMS data model.

| Physical table | SQLAlchemy model | Owner | Key fields / constraints | Relationships and behavior |
|---|---|---|---|---|
| prompts | Prompt | M2 Prompt Lab | id PK; title VARCHAR(160); content TEXT; category VARCHAR(80); created_at; updated_at | No foreign keys. Prompt CRUD endpoints are implemented and API-tested. |
| academy_courses | Course | M1 AI Academy | id PK; title VARCHAR(180); description TEXT; level VARCHAR(40); sort_order | Parent of academy_lessons via FK. |
| academy_lessons | Lesson | M1 AI Academy | id PK; course_id FK; title VARCHAR(180); content TEXT; sort_order | FK academy_courses.id ON DELETE CASCADE. |
| academy_lesson_progress | LessonProgress | M1 AI Academy | id PK; lesson_id FK; completed; completed_at; UNIQUE(lesson_id) | Single-user progress record; FK academy_lessons.id ON DELETE CASCADE. No user_id/tenant_id. |
| academy_lesson_translations | LessonTranslation | M1 AI Academy | id PK; lesson_id FK; locale VARCHAR(5); title; content; UNIQUE(lesson_id, locale) | One localized content record per lesson/locale; FK cascade delete. |
| academy_lesson_variants | LessonVariant | M1 AI Academy | id PK; lesson_id FK; version VARCHAR(24); locale VARCHAR(5); title; content; UNIQUE(lesson_id, version, locale) | Separately authored lesson version per locale; FK cascade delete. |
| academy_lesson_variant_progress | LessonVariantProgress | M1 AI Academy | id PK; lesson_id FK; version VARCHAR(24); completed; completed_at; UNIQUE(lesson_id, version) | Progress isolated by lesson/version, not by locale or user; FK cascade delete. |

### Physical schema findings

1. The current MVP is single-user. Progress tables do not include user_id or tenant_id; do not expose the application as multi-user without a schema and authorization migration.
2. Base lesson progress is unique by lesson_id. Advanced/variant progress is unique by lesson_id + version. API smoke tests verify base and advanced progress are independent.
3. Variant content is unique by lesson_id + version + locale, while progress is shared across locales for the same lesson/version. This is a deliberate current schema property; confirm whether future Academy 1.0 should preserve it.
4. Course/lesson deletion cascades to dependent lessons/translations/variants/progress.
5. No object-storage, vector-index, identity, audit, workflow, exercise, assessment, skill or Mentor tables are present in the current MVP models.
6. The database engine is configured through DATABASE_URL; Docker Compose provides PostgreSQL 16 on a private network. The local default URL in database.py is development-only.

### Migration implications

- Multi-user support requires adding user/tenant ownership to progress, submissions, assessments, skills, recommendations and other user-owned entities, with migration and authorization tests.
- Academy 1.0 exercise, assessment, skill, recommendation and Mentor entities are target model families, not present physical tables.
- Any change to uniqueness/cascade semantics requires a data migration and regression tests; do not alter these constraints silently.

**Evidence source:** app/models.py and app/database.py on the canonical main branch.

## 8. User approval boundary — 2026-12-19

The user approved one authoritative writer per domain, explicit cross-module contracts and the provider-neutral storage boundary. The physical MVP SQLAlchemy schema inventory is verified from code. The proposed target entity decomposition is not an approved physical schema; Academy practice/assessment/skills/Mentor entities and multi-user ownership remain target design work. GAP-034 remains PARTIAL / OPEN.