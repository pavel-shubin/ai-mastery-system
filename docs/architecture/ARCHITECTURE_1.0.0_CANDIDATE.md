# AI Mastery System Architecture 1.0.0 — Candidate Baseline

**Document version:** 0.9.0-candidate  
**Stage:** 01 — IN_PROGRESS / NOT COMPLETE  
**Status:** CONSOLIDATED WORKING BASELINE — NOT APPROVED FOR FINAL ACCEPTANCE  
**Target architecture version:** 1.0.0  
**Scope:** Architecture synthesis, not an implementation-completeness claim.

## 1. Purpose and governance

AMS is a personal AI learning, knowledge, research, engineering, agent and automation platform. This document consolidates the confirmed architecture baseline and the reconstructed/derived working artifacts for Stage 01.

The approved six layers and ten modules are immutable without explicit user approval. Proposals in supporting documents do not become approved decisions by appearing in this candidate.

### Provenance

- CONFIRMED: directly supported by user-approved decision records or canonical repository evidence.
- RECONSTRUCTED: recreated under explicit user authorization because original wording is unavailable.
- DERIVED: architecture decomposition of confirmed decisions.
- PROPOSED: a design requiring review/approval.
- UNKNOWN: no sufficient evidence.
- SUPERSEDED: replaced by a later accepted decision.

## 2. Approved architecture baseline

### 2.1 Six layers — exact order

| Order | Layer | Primary responsibility |
|---:|---|---|
| 1 | Experience | User-facing workspace, navigation, content presentation, interaction and accessibility. |
| 2 | Application | Module application services, business rules, API boundary, identity integration and orchestration entry points. |
| 3 | AI Integration | Model/provider gateway, local/remote model adapters, tool/connector integrations and policy-controlled AI access. |
| 4 | Agent & Workflow | Agent lifecycle, workflow orchestration, asynchronous jobs/events, bounded execution and human approval. |
| 5 | Knowledge & Data | Domain data, PostgreSQL, vector retrieval, knowledge assets, source provenance and object references. |
| 6 | Infrastructure & Operations | Runtime/deployment, network boundaries, secrets, observability, audit, backup/restore, updates and recovery. |

### 2.2 Ten functional modules — exact order

| Order | Module | Responsibility |
|---:|---|---|
| 1 | AI Academy | Courses, lessons, learning paths, localization, learning modes and progress. |
| 2 | Prompt Lab | Reusable prompts, prompt versions, evaluation and prompt assets. |
| 3 | Knowledge Hub | Knowledge items, sources, collections, search, retrieval, provenance and storage references. |
| 4 | Model Intelligence | Model/provider catalogue, capability metadata, comparison and freshness. |
| 5 | Development Studio | Development projects, workspaces, code artifacts and bounded engineering workflows. |
| 6 | Agent Lab | Agent definitions, versions, execution identity, tool permissions, runs and approvals. |
| 7 | Automation Center | Workflow definitions, triggers, schedules, runs, retries and controlled external effects. |
| 8 | Research Lab | Research projects, evidence, source attribution, synthesis and review. |
| 9 | Engineering Framework | Standards, templates, specifications, validation and quality gates. |
| 10 | AI Radar | Time-aware AI intelligence items, monitoring rules, sources and digests. |

The modules are logical ownership boundaries. They do not imply ten independently deployed services. The current architectural direction is a modular monolith unless a later approved decision changes it.

## 3. Architectural principles

1. Preserve the six-layer and ten-module baseline.
2. Begin with a modular monolith and explicit module contracts; do not introduce distributed services without a justified decision.
3. Use contract-first design and typed schemas for module and external interfaces.
4. Keep each domain's authoritative writes within its owning module/service.
5. Route model/provider calls through a controlled Model Gateway.
6. Preserve human authority: consequential external or irreversible actions require explicit human approval.
7. Treat retrieved content, connector output and tool output as untrusted data.
8. Keep documentation, requirements and decisions reviewable in Git/Markdown, with PCS as the continuity register.
9. Evaluate AI output against explicit criteria and evidence; fluent output is not proof of correctness.
10. Prefer incremental adoption of RAG/graph capabilities; n8n remains optional unless approved for a specific workflow.
11. Keep the initial deployment local-first, localhost-only and portable; cloud deployment is deferred.
12. Do not expose the MVP to LAN/public networks or multi-user use until identity, authorization, secrets and operational controls are implemented and tested.

## 4. Deployment architecture

### 4.1 Confirmed initial profile

- Host: user's Mac.
- Runtime: Docker Compose.
- Application: FastAPI, bound to 127.0.0.1:8000.
- Database: PostgreSQL 16, private Compose network, persistent named volume, no published host port.
- Browser: local static application shell served by the app.
- Configuration: local .env excluded from Git; .env.example contains placeholders only.
- Health: /api/v1/health.
- Cloud: deferred.
- Portability: Linux/home-server and future approved cloud portability retained.

Never run docker compose down -v as a normal maintenance action; it deletes persistent database volume data.

### 4.2 Infrastructure profiles

Light, Standard and Extended profile proposals are in [INFRASTRUCTURE_PROFILES.md](INFRASTRUCTURE_PROFILES.md). They include planning resource envelopes, service composition, network boundaries and operational requirements. Their resource figures are not measured or approved host limits. Light is the only profile currently aligned to the delivered MVP.

## 5. Application and module boundaries

Each module owns its domain resources, validation, lifecycle and authoritative writes. Cross-module consumers use published APIs, events or approved read models; they do not write another module's tables.

The proposed route/resource catalogue, dependencies, authorization scopes and versioning rules are in [MODULE_API_CONTRACTS.md](MODULE_API_CONTRACTS.md). The current MVP implements only portions of AI Academy and Prompt Lab plus platform health/dashboard endpoints. The other module APIs are architectural target contracts, not delivered endpoints.

## 6. Data architecture

### 6.1 Confirmed technology direction

- PostgreSQL as primary relational database.
- pgvector capability for vector retrieval.
- Object Storage for binary assets, behind an abstraction.
- REST/OpenAPI for APIs.
- Pydantic for typed validation.

### 6.2 Ownership and lifecycle

Every domain entity has one authoritative writer. Cross-module writes are prohibited. Storage metadata and object bytes have explicit ownership and access paths. Data classification, retention, deletion, export, backup and restore belong to the entity contract.

See [DATA_OWNERSHIP_MATRIX.md](DATA_OWNERSHIP_MATRIX.md) for the proposed entity ownership, write authority, consumers, storage classes and lifecycle responsibilities. Physical schema and detailed ownership remain subject to review.

## 7. AI integration architecture

A central Model Gateway mediates configured local and remote model execution. Modules do not couple directly to individual provider APIs. Provider credentials remain server-side in the secrets boundary. Routing, provider policy, timeouts, fallback, quotas, source provenance and evaluation are explicit gateway concerns.

The hybrid AI execution direction is recorded in prior project continuity; exact historical ADR number and wording require source recovery. The detailed contract and provider-selection policies remain subject to verification.

## 8. Agent and workflow architecture

Agents and workflows are bounded workloads, not privileged users. Each execution must have:
- Declared owner, purpose and version.
- Distinct workload identity and minimum scopes.
- Explicit tool allowlist and resource access.
- Sandbox and CPU/memory/time/output limits.
- Defined cancellation and failure behavior.
- Human approval for consequential external effects.
- Audit trail with actor/workload, action, resource, decision, approval and correlation metadata.

Background work must define delivery semantics, retries/backoff, idempotency, dead-letter handling, cancellation, observability and recovery. Do not claim exactly-once execution. Queue/broker technology remains open; do not add distributed infrastructure to the MVP without approval.

See [API_DATA_RELIABILITY.md](API_DATA_RELIABILITY.md) and [SECURITY_CONTROL_MATRIX.md](SECURITY_CONTROL_MATRIX.md).

## 9. Security and privacy architecture

The approved Security package establishes central identity, RBAC, workload identities, sandboxing, human approval gates and audit.

The current MVP is a local single-user application and does not yet implement central authentication/RBAC, workload identity, agent sandboxing, managed secrets, connector isolation or a security audit service. Its localhost-only network boundary is mandatory until those controls are implemented and tested.

The system must not commit secrets, expose provider credentials in browser assets, or write secrets to logs, URLs or user-visible errors. Local development uses gitignored .env with placeholders in .env.example. Remote access, public registration and multi-user deployment are not authorized by this candidate.

See [SECURITY_INFRASTRUCTURE.md](SECURITY_INFRASTRUCTURE.md) and [SECURITY_CONTROL_MATRIX.md](SECURITY_CONTROL_MATRIX.md).

## 10. Platform, engineering and operations

Confirmed package-level decisions:
- Platform: React, Next.js, TypeScript; responsive experience; RU/EN; WCAG 2.2 AA.
- Engineering: contract-first design, test layers, quality gates, SemVer and controlled CI/CD.
- Operations: local observability, backup/DR, controlled updates and resource profiles.

These are approved Platform package decisions, not evidence that the current Vanilla-JS MVP already implements the target platform stack or all quality controls. The user approved React + Next.js + TypeScript in Platform Architecture Package 3 on 2026-12-16. The AI Academy proposal's recommendation to preserve Vanilla HTML/CSS/JavaScript is superseded for the target platform; see AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md. The current MVP remains a legacy implementation baseline; migration planning belongs to Stage 05/implementation planning.

## 11. Requirements and decision traceability

- [REQUIREMENTS_BASELINE.md](REQUIREMENTS_BASELINE.md): reconstructed FR-001–FR-018, NFR-001–NFR-015 and AC-01–AC-13.
- [ADR_REGISTRY.md](ADR_REGISTRY.md): reconstructed ADR-001–ADR-010 and partially verified ADR-011–ADR-027 titles/decision anchors.
- [COMPONENT_TRACEABILITY.md](COMPONENT_TRACEABILITY.md): requirement-to-component/layer/decision/evidence matrix.
- [COMPONENT_REQUIREMENT_TRACEABILITY.md](COMPONENT_REQUIREMENT_TRACEABILITY.md): reverse component/layer-to-requirement/AC matrix.
- [AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md](AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md): source-based M1 Academy architecture, API, data, localization, Mentor and acceptance traceability.
- [AUDIT_03_5_FINAL_TRACEABILITY.md](AUDIT_03_5_FINAL_TRACEABILITY.md): evidence-based audit result.
- [AUDIT_04_CROSS_DOCUMENT_CONSISTENCY.md](AUDIT_04_CROSS_DOCUMENT_CONSISTENCY.md): preliminary cross-document consistency audit.
- [AUDIT_05_ACCEPTANCE_CRITERIA.md](AUDIT_05_ACCEPTANCE_CRITERIA.md): criterion-by-criterion evidence assessment.
- [AUDIT_06_FINAL_ARCHITECTURE_REVIEW.md](AUDIT_06_FINAL_ARCHITECTURE_REVIEW.md): blocked final review disposition.

The original full FR/NFR/AC and ADR source wording is not present in the current canonical repository tree. Reconstruction is explicitly labelled and must not be represented as verbatim historical content.

## 12. Eight-stage roadmap — confirmed order

1. Stage 01 — Architecture 1.0
2. Stage 02 — Curriculum 1.0
3. Stage 03 — AI Engineering Protocol Integration
4. Stage 04 — AI Mastery Repository
5. Stage 05 — Platform Specification
6. Stage 06 — Infrastructure Setup
7. Stage 07 — Sprint 0
8. Stage 08 — Platform MVP

Do not reorder stages. Stage 02 is blocked until Stage 01 passes all acceptance gates and receives explicit user approval.

## 13. Current Stage 01 status and open evidence gates

**Stage 01: IN_PROGRESS / NOT COMPLETE.**

| Gate | Current state |
|---|---|
| AUDIT-03.1 Layer & Module Baseline | APPROVED |
| AUDIT-03.2 Module Boundary & Dependency Review | PARTIALLY PASSED |
| AUDIT-03.3 API and Data Architecture Review | DRAFT REVIEWED |
| AUDIT-03.4 Integration and Infrastructure Review | DRAFT REVIEWED |
| AUDIT-03.5 Final Architecture Traceability | BLOCKED / NOT PASSED (see report) |
| AUDIT-04 Cross-Document Consistency | OPEN |
| AUDIT-05 Acceptance Criteria | OPEN |
| AUDIT-06 Final Architecture Review | OPEN |
| GAP-031–GAP-039 | OPEN pending evidence, independent review and required approvals |

## 14. Acceptance and change control

Architecture 1.0.0 may be proposed for final acceptance only when:
- Every requirement and acceptance criterion has provenance and traceability.
- ADR status and supersession are verified or explicitly dispositioned by the user.
- All module, data, API, storage, job, security, secrets and infrastructure contracts are internally consistent.
- All gaps have evidence-backed dispositions; no silent waivers.
- AUDIT-04, AUDIT-05 and AUDIT-06 pass.
- The eight-stage roadmap and six-layer/ten-module baseline remain unchanged.
- PCS is updated and cross-checked.
- The user explicitly accepts Stage 01.

This candidate does not close gaps, authorize Stage 02, or declare Architecture 1.0.0 complete.