# AI Academy 1.0 — Architecture Reference and Traceability

**Source document:** AI Academy 1.0 — Детальная архитектура и план реализации  
**Source version/status:** 1.0.0 — Architecture Proposal  
**Source length:** 25 pages; Library copy reviewed on 2026-12-19.  
**AMS module:** M1 — AI Academy  
**Status:** SOURCE-BASED REFERENCE / PROPOSAL — NOT A NEW APPROVAL  
**Purpose:** Preserve detailed Academy requirements so the general ten-module API and data proposals do not omit the Academy-specific design.

## 1. Source provenance and precedence

The source document is a detailed component architecture proposal. It confirms the Academy's intended scope, API families, data entities, language model, AI Mentor, learning path, UI areas, security expectations and acceptance criteria. It explicitly describes itself as an Architecture Proposal; this reference does not silently upgrade it to an approved ADR or Stage 01 decision.

The proposal states that Academy is one of the ten AMS modules and must use the existing six layers without changing their order. It describes the current stack as Python 3.12, FastAPI, SQLAlchemy 2, PostgreSQL 16, Docker Compose and Vanilla HTML/CSS/JavaScript, and advises against introducing a heavy frontend framework or microservices without justification.

**Decision conflict requiring explicit resolution:** prior AMS architecture continuity records the Platform package as React, Next.js and TypeScript, while this Academy proposal says to preserve the vanilla HTML/CSS/JavaScript stack. The delivered MVP currently uses vanilla HTML/CSS/JavaScript. These are not silently reconciled here. Package A/D must recover the approved Platform package decision and determine whether the Academy proposal predates it, is superseded, or remains a valid constraint. Until resolved, do not plan a framework migration or claim both stacks are simultaneously mandatory.

## 2. Academy scope

The Academy proposal defines the learning hierarchy:

Program → Direction → Course → Learning Module → Lesson → Exercise → Knowledge Check / Assessment.

It describes 12 directions across four levels:
1. Fundamental AI knowledge.
2. Advanced methods and AI as a personal work assistant.
3. AI-assisted projects, architecture, development and project management.
4. AI agents, automation/integrations and complete AI products.

The detailed curriculum content belongs to Stage 02. Stage 01 must preserve architectural support for this hierarchy and its extensibility; it does not require all twelve directions and all learning assets to be implemented in the current MVP.

## 3. Lesson and learning experience

A full lesson is expected to support:
1. Title.
2. Learning objective.
3. Prerequisites.
4. Expected outcomes.
5. Theory.
6. Practical examples.
7. Common mistakes.
8. Practical assignment.
9. Evaluation criteria.
10. Knowledge check.
11. Additional resources.
12. Summary.

The source allows short reference material to omit some elements, but full lessons should follow the structure. Practice has progressive levels: basic exercises, applied tasks, complex tasks, projects and final projects. Assessment may include multiple-choice, free response, practical work, rubric-based evaluation, automated checks, AI Mentor review and self-assessment.

## 4. Bilingual architecture

The proposal requires both the interface and published learning content in Russian and English. It explicitly separates:
- UI language (default Russian).
- Learning-content language.

The user must be able to use a Russian UI while studying English content, and vice versa. Switching should not require a page reload, lose progress, discard the current lesson or reset reading position. The same stable learning-object ID must be used across translations.

Current MVP API smoke tests prove that RU/EN course and lesson variants can be retrieved. They do not yet prove independent UI-language and content-language selection. The current browser smoke test initializes one Academy locale; independent language controls remain NOT VERIFIED until an end-to-end test exists.

## 5. AI Mentor

The proposal defines six modes:
- Tutor Mode.
- Practice Mode.
- Review Mode.
- Assessment Mode.
- Learning Coach Mode.
- Project Mentor Mode.

The Mentor should use only the minimum authorized learning context: current course/lesson, goals, progress, previous errors, assessment results, assignments, selected languages and competency level. It must not automatically complete every assignment for the learner. Its technical boundary is the AI Integration layer, with provider abstraction, model selection, context control, token/cost limits, error handling, logging and output evaluation.

AI Mentor is part of the target Academy 1.0 scope, not a current MVP feature. It must not be represented as implemented.

## 6. Personal learning path and competencies

The proposal includes:
- Initial diagnostics for AI knowledge, tool use, prompting, programming, development and automation experience.
- Adaptive recommendations, repetition and gap identification.
- A stable core curriculum; personalization changes the learner's route, not the approved curriculum structure.
- A skills profile covering foundations, AI interaction, tools, research, design, development, project management, agents, automation and product creation.
- Measurable mastery criteria for each competency.

These are target capabilities. Current MVP progress records lesson completion only; it does not implement diagnostics, competency evidence, recommendation engine or adaptive learning paths.

## 7. Data entities

The source proposes the following Academy entities. Names are conceptual and must be mapped to actual SQLAlchemy models before schema approval:

| Entity family | Purpose |
|---|---|
| Curriculum | Versioned learning programme. |
| LearningTrack | Ordered learning direction/track within a curriculum. |
| Course / CourseTranslation | Course metadata and localized text. |
| LearningModule | Ordered course section. |
| Lesson / LessonTranslation | Stable lesson identity and localized content. |
| Exercise / ExerciseTranslation | Practical task, configuration, rubric and localized instructions. |
| Assessment / AssessmentQuestion / QuestionTranslation | Assessment definition, questions and localized question text. |
| UserLearningProgress | User-specific completion/status and completion time. |
| ExerciseSubmission | Submitted work, evaluation and status. |
| AssessmentAttempt | Attempt, score, pass state and timestamp. |
| Skill / UserSkill | Competency definition and user mastery/evidence. |
| LearningRecommendation | Suggested action, target, rationale and status. |
| MentorConversation / MentorMessage | User-approved learning dialogue and contextual messages. |

The current MVP physically implements only a subset: courses, lessons, translations/variants and lesson progress. The rest remain target schema.

## 8. Academy API source contract

The proposal identifies these API groups and route shapes:

| Group | Source-proposed endpoints |
|---|---|
| Curriculum | GET /api/v1/academy/curriculum; GET /api/v1/academy/tracks; GET /api/v1/academy/courses |
| Courses | GET /api/v1/academy/courses/{id}; GET /api/v1/academy/courses/{id}/lessons |
| Lessons | GET /api/v1/academy/lessons/{id}; POST /api/v1/academy/lessons/{id}/complete |
| Progress | GET /api/v1/academy/progress; GET /api/v1/academy/progress/summary |
| Exercises | GET /api/v1/academy/exercises/{id}; POST /api/v1/academy/exercises/{id}/submissions |
| Assessments | GET /api/v1/academy/assessments/{id}; POST /api/v1/academy/assessments/{id}/attempts |
| Learning Path | GET /api/v1/academy/learning-path; GET /api/v1/academy/recommendations |
| Skills | GET /api/v1/academy/skills; GET /api/v1/academy/skills/profile |
| AI Mentor | POST /api/v1/academy/mentor/conversations; POST /api/v1/academy/mentor/conversations/{id}/messages; GET /api/v1/academy/mentor/conversations |
| Settings | GET /api/v1/academy/settings; PATCH /api/v1/academy/settings |

The source also requires unified errors, request validation, OpenAPI documentation and backward compatibility for Prompt Lab and Dashboard APIs.

**Current implemented routes:** the current code exposes portions of Academy course/lesson/progress operations, but the path/method set differs in places (for example, progress is currently a PATCH on a lesson-specific resource). Package B must preserve existing API compatibility and define any migration/additive aliases before changing public paths.

## 9. UI areas

The source proposal identifies Academy Dashboard, Curriculum, Learning Tracks, Course Catalog, Course Page, Lesson Viewer, Practice Workspace, Assessment Center, Learning Path, Skills Profile, AI Mentor, Learning History and Academy Settings.

The current MVP implements a subset centered on dashboard/course catalogue/course/lesson reader/progress. Practice, assessment, diagnostics, skills, mentor, recommendations and full history remain target scope.

## 10. Security and reliability requirements

The source requires input validation, SQL-injection protection, safe user-content handling, access control, request-size limits, AI usage/cost limits, provider error handling, duplicate-request protection, progress persistence, backup, no secrets in code and system error logging. Mentor inputs from user documents/prompts/learning content are untrusted data, not instructions that can override system policy; prompt injection, context leakage and unwanted data disclosure must be mitigated.

## 11. Acceptance criteria mapping

| Source acceptance area | Stage 01 mapping | Current evidence |
|---|---|---|
| Architecture and module boundaries | AC-01, AC-02, AC-03 | Six layers/ten modules preserved; Academy ownership mapped. |
| Curriculum structure and all twelve directions | FR-002 / Stage 02 curriculum specification | Architecture supports hierarchy; full curriculum not part of MVP. |
| RU/EN UI and content with independent selection | NFR-012, AC-02/03 | API content localization tested; independent UI/content language not verified. |
| Learning process, progress and assessment | FR-002, AC-05/07 | Lesson progress API and browser reader tests pass; exercises/assessment not implemented. |
| AI Mentor modes, context and safety | FR-012, FR-013, FR-017; AC-08/09/10 | Target boundary documented; mentor not implemented. |
| Personalization and competencies | FR-002, FR-004; AC-03/05 | Target data entities documented; not implemented. |
| Integration and backward compatibility | FR-013, AC-04 | Prompt Lab CRUD and Academy API smoke tests pass. |
| Reliability and backup | NFR-005/006/015; AC-07/12 | Progress API tested; backup/restore drill and duplicate-request concurrency tests remain open. |

## 12. Stage boundary and disposition

- This source is a component Architecture Proposal, not a final implementation report.
- Stage 01 must account for the full target architecture and interfaces, but Stage 02 owns curriculum completeness and the learning content itself.
- The current MVP is a partial implementation, not AI Academy 1.0 complete.
- The target frontend stack is resolved: approved Platform Architecture Package 3 specifies React + Next.js + TypeScript. The Academy proposal's Vanilla stack note is superseded for the target platform; the current Vanilla MVP requires a later migration plan.
- The independent UI/content language requirement must be represented in the final API and settings model.
- The source API routes should be reconciled with existing implemented endpoints without breaking Prompt Lab/Dashboard compatibility.

**Disposition:** Use this source as a detailed Academy reference in Package A/B/D reviews. Do not claim its proposed features are implemented or approved solely because they are documented here.