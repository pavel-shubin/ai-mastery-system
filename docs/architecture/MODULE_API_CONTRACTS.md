# AMS Architecture 1.0.0 — Module API Contract Catalogue

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED CONTRACT DIRECTION — DETAILED SCHEMAS / VERIFICATION OPEN  
**Gap:** GAP-033  
**Contract style:** REST/OpenAPI, typed Pydantic schemas, versioned under /api/v1  
**Decision basis:** The approved Data & API package confirms REST/OpenAPI and Pydantic. The routes below are proposed contract surfaces for the ten approved modules; they are not claims that all routes are implemented.

## 1. Common contract envelope

All module APIs follow these proposed conventions:

- Base path: /api/v1/{module-resource}.
- JSON request and response bodies; UTF-8.
- Stable opaque/integer resource IDs; never use display titles as identifiers.
- OpenAPI document generated from server-side typed schemas.
- Authentication and authorization are server-side. No module may rely on UI-only access restrictions.
- Errors use a common structure: code, message, request_id, and optional field_errors. Never include secrets or raw provider responses.
- Collection endpoints support bounded pagination and deterministic ordering.
- Long-running work returns 202 Accepted with a run/job ID and a status resource.
- Mutating requests that may be retried or trigger external side effects accept an idempotency key.
- All contracts carry a major schema version; backward-compatible optional additions are minor changes. Breaking changes require a new version or approved migration.
- Module-owned data is written only by its owning module/service.

The exact authentication mechanism, error schema, pagination envelope, API versioning policy, and numeric limits remain to be approved. The route names below are illustrative proposals.

## 2. Module contract catalogue

| Module | Proposed resource surface | Core operations | Authoritative owner | Dependencies | Authorization boundary |
|---|---|---|---|---|---|
| M1 AI Academy | Source proposal: /academy/curriculum, /academy/tracks, /academy/courses, /academy/courses/{id}, /academy/courses/{id}/lessons, /academy/lessons/{id}, /academy/lessons/{id}/complete, /academy/progress, /academy/progress/summary, /academy/exercises/{id}/submissions, /academy/assessments/{id}/attempts, /academy/learning-path, /academy/recommendations, /academy/skills, /academy/skills/profile, /academy/mentor/conversations, /academy/settings | Curriculum/catalogue; localized/versioned lesson; completion/progress; exercise submissions; assessment attempts; learning path/recommendations; skill profile; Mentor conversation; settings | AI Academy | Identity, Knowledge Hub, Storage, Model Gateway for Mentor, Job/Event for assessments/recommendations | academy:read; academy:progress:write; academy:practice:submit; academy:assessment:attempt; academy:mentor:use; academy:settings:write; academy:content:manage |
| M2 Prompt Lab | /prompts, /prompts/{id}/versions, /prompts/{id}/evaluations | Create/read/update/archive prompt; create version; compare versions; submit evaluation | Prompt Lab | Identity, Model Gateway, Knowledge Hub | prompts:read; prompts:write; prompts:evaluate |
| M3 Knowledge Hub | /knowledge/items, /knowledge/sources, /knowledge/search, /knowledge/collections | Ingest source; create/update item; retrieve; search; manage collection; export/delete | Knowledge Hub | Identity, Storage, vector index, Job/Event Service | knowledge:read; knowledge:write; knowledge:admin |
| M4 Model Intelligence | /models, /providers, /models/{id}/capabilities, /models/compare | List/refresh model metadata; retrieve capabilities; compare; mark source freshness | Model Intelligence | Model Gateway, external metadata adapters, Research Lab | models:read; models:curate |
| M5 Development Studio | /development/projects, /development/workspaces, /development/runs, /development/artifacts | Create project; open workspace; submit bounded run; inspect logs; save artifact | Development Studio | Identity, Agent Lab, Engineering Framework, Knowledge Hub | development:read; development:write; development:execute |
| M6 Agent Lab | /agents, /agents/{id}/versions, /agent-runs, /agent-runs/{id}/approvals | Define/version agent; validate policy; start/cancel run; inspect run; request/record approval | Agent Lab | Identity, Model Gateway, connector gateway, sandbox, audit, Job/Event Service | agents:read; agents:manage; agents:execute; approvals:decide |
| M7 Automation Center | /workflows, /workflow-runs, /triggers, /schedules | Define/version workflow; validate; enable/disable; trigger run; inspect/cancel run | Automation Center | Agent Lab, Job/Event Service, connector gateway, approval service | workflows:read; workflows:manage; workflows:execute |
| M8 Research Lab | /research/projects, /research/evidence, /research/syntheses, /research/reviews | Create project; attach source; record evidence; synthesize; submit/review findings | Research Lab | Knowledge Hub, Model Gateway, Model Intelligence, audit | research:read; research:write; research:review |
| M9 Engineering Framework | /engineering/standards, /engineering/templates, /engineering/specifications, /engineering/validations | Publish/version standard; retrieve template; create specification; run validation | Engineering Framework | Knowledge Hub, Development Studio, CI evidence | engineering:read; engineering:curate; engineering:validate |
| M10 AI Radar | /radar/items, /radar/sources, /radar/rules, /radar/digests | Ingest/update intelligence item; track source; manage monitoring rule; generate digest | AI Radar | Research Lab, Model Intelligence, Automation Center, Job/Event Service | radar:read; radar:curate; radar:manage |

## 3. Contract details required per operation

Every operation must specify:
1. Contract ID and schema version.
2. Owning module and operation owner.
3. HTTP method/path or internal interface name.
4. Request schema, validation limits, and required fields.
5. Response schema and stable identifiers.
6. Authentication requirement and exact permission scope.
7. Data classification and ownership.
8. Side-effect classification and idempotency requirement.
9. Timeout, retry, cancellation, and failure semantics.
10. Audit event and correlation fields.
11. Compatibility and deprecation policy.
12. Positive, negative, boundary, and failure test cases.

## 4. Cross-module interaction rules

- Consumers call the owner module's contract; they do not write its database tables.
- A module may subscribe to published domain events but may not assume delivery is exactly once.
- Cross-module workflows use explicit orchestration in Agent Lab/Automation Center or a platform service; avoid hidden synchronous chains.
- Data returned to a consumer is minimized to the fields required for that contract.
- A module cannot pass its user permissions to an agent or connector without an explicit workload delegation policy.
- Model provider credentials remain inside the Model Gateway / secrets boundary.
- Storage object access is mediated by the Storage Service; direct bucket credentials are not exposed to modules or browsers.

## 5. Current MVP mapping

Implemented HTTP surfaces verified in app/main.py:
- GET /api/v1/health
- GET /api/v1/dashboard
- GET /api/v1/academy/courses
- GET /api/v1/academy/lessons/{id}
- PATCH /api/v1/academy/lessons/{id}/progress
- GET/POST /api/v1/prompts
- PATCH/DELETE /api/v1/prompts/{id}

The current MVP implements portions of M1 AI Academy and M2 Prompt Lab plus platform health/dashboard endpoints. The other eight module APIs are architecture contracts only, not implemented features. Current API paths do not yet uniformly enforce the proposed authentication scopes; the app is intentionally local-only and is not approved for LAN/public exposure.

## 6. Acceptance tests

- Validate generated OpenAPI against the published schema and check for duplicate operation IDs.
- Verify every route has an owner, schema, permission, error contract, and version.
- Verify cross-module consumers cannot write owner data directly.
- Verify unauthorized requests fail server-side.
- Verify idempotency on retried writes and external effects.
- Verify long-running operations expose status and safe cancellation.
- Verify error responses and logs do not expose secrets or sensitive payloads.

**Disposition:** This catalogue establishes a reviewable contract baseline. GAP-033 remains OPEN until all operation schemas are versioned, security scopes are approved, and Package D independently verifies ownership and compatibility.

### M1 — Academy source contract reconciliation

The detailed Academy 1.0 source proposal and its full endpoint groups are mapped in [AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md](AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md). Its paths are target contract proposals. Existing implemented routes differ in places; additive compatibility or a migration plan is required before changing existing API paths. The source also requires independent UI-language and learning-content-language settings, which the current smoke suite does not yet prove.


## 7. User approval boundary — 2026-12-19

The user approved the ten-module ownership boundaries and contract-first REST/OpenAPI/Pydantic direction. This does not approve every illustrative route or exact operation schema. Authentication scopes, error/pagination envelopes, idempotency behavior, compatibility rules and per-operation schemas require detailed design and verification. GAP-033 remains PARTIAL / OPEN.