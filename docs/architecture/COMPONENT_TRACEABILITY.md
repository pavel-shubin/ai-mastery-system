# AMS Architecture 1.0.0 — Requirement-to-Component Traceability

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED RECONSTRUCTED BASELINE MAPPING — INDEPENDENT ROW REVIEW OPEN  
**Stage:** 01  
**Related gaps:** GAP-031, GAP-032  
**Source baseline:** [Requirements Baseline](REQUIREMENTS_BASELINE.md), [ADR Registry](ADR_REGISTRY.md)

This matrix maps the reconstructed requirement identifiers to the approved architecture baseline. Because original requirement wording is unavailable, mappings are derived from the explicitly labelled reconstructed baseline and must be reviewed. A mapping does not prove implementation completion.

## 1. Approved architecture components

### Six layers (fixed order)

L1 Experience; L2 Application; L3 AI Integration; L4 Agent & Workflow; L5 Knowledge & Data; L6 Infrastructure & Operations.

### Ten modules (fixed order)

M1 AI Academy; M2 Prompt Lab; M3 Knowledge Hub; M4 Model Intelligence; M5 Development Studio; M6 Agent Lab; M7 Automation Center; M8 Research Lab; M9 Engineering Framework; M10 AI Radar.

Cross-cutting platform components used in this matrix: Identity & Access, API Gateway / Application API, Model Gateway, Storage Service, Job/Event Service, Secrets Boundary, Observability & Audit, Deployment & Operations.

## 2. Functional requirement traceability — RECONSTRUCTED

| ID | Primary component(s) | Layer(s) | Related decision anchors | Verification evidence expected |
|---|---|---|---|---|
| FR-001 | Experience shell, dashboard, navigation; all modules | L1, L2 | ADR-001, ADR-026 | Dashboard exposes approved modules; navigation and availability states tested. |
| FR-002 | M1 AI Academy | L1, L2, L5 | ADR-003, ADR-008 | Catalogue, bilingual lessons, track/sequence behavior, progress persistence tests. |
| FR-003 | M2 Prompt Lab | L1, L2, L5 | ADR-003, ADR-005 | Prompt CRUD, versioning, evaluation, and persistence tests. |
| FR-004 | M3 Knowledge Hub; Storage Service | L2, L5, L6 | ADR-004, ADR-008, ADR-009 | CRUD, metadata, retrieval, provenance, access and lifecycle tests. |
| FR-005 | M4 Model Intelligence | L2, L3, L5 | ADR-005, ADR-017 | Model catalogue/comparison, provider metadata and freshness/source tests. |
| FR-006 | M5 Development Studio; Engineering Framework | L1, L2, L3, L4 | ADR-001, ADR-003 | Representative development workflow and artifact retention tests. |
| FR-007 | M6 Agent Lab; Identity, sandbox, approval and audit services | L2, L3, L4, L6 | ADR-007, ADR-023 | Workload identity, scoped tools, sandbox, approval and audit tests. |
| FR-008 | M7 Automation Center; Job/Event Service | L2, L4, L6 | ADR-010 (proposal only) | Workflow lifecycle, retry, cancellation, failure and approval tests. |
| FR-009 | M8 Research Lab; M3 Knowledge Hub | L1, L2, L3, L5 | ADR-006, ADR-009 | Evidence provenance, source attribution, synthesis and review tests. |
| FR-010 | M9 Engineering Framework | L1, L2, L5, L6 | ADR-008 | Versioned standards/templates and quality-gate validation. |
| FR-011 | M10 AI Radar; M8 Research Lab; M4 Model Intelligence | L2, L3, L5 | ADR-006, ADR-009 | Source, publication/observation date, freshness and review-state checks. |
| FR-012 | Model Gateway; local/remote provider adapters | L3, L4, L6 | ADR-005, ADR-017 | Provider routing, policy, timeout, fallback and credential-boundary tests. |
| FR-013 | Connector boundary; Identity & Access; Model Gateway | L2, L3, L4, L6 | ADR-005, ADR-007 | Scoped authorization, connector lifecycle, error and revocation tests. |
| FR-014 | Identity & Access; RBAC; session boundary | L2, L6 | ADR-011, ADR-012 | Authenticated-only access, denial paths, owner role and future isolation tests. |
| FR-015 | PostgreSQL; pgvector; Storage Service | L5, L6 | ADR-004, ADR-014 | Schema, ownership, persistence, vector extension and object-access tests. |
| FR-016 | Job/Event Service; Agent Lab; Automation Center | L4, L6 | ADR-001, ADR-006 | Idempotency, retry, delivery, cancellation and recovery tests. |
| FR-017 | Observability & Audit | L2, L4, L6 | ADR-006, ADR-007, ADR-023 | Correlation, access control, retention and secret-redaction tests. |
| FR-018 | Deployment & Operations; Backup/Restore; Secrets Boundary | L6 | ADR-002 (superseded), ADR-015 | Config, backup/restore, update, rollback and local-first exposure tests. |

## 3. Non-functional requirement traceability — RECONSTRUCTED

| ID | Architecture component(s) | Layer(s) | Verification evidence expected |
|---|---|---|---|
| NFR-001 | Identity, RBAC, workload identity, sandbox, security policy | L2, L3, L4, L6 | Threat review; positive/negative authorization and sandbox tests. |
| NFR-002 | Identity & Access; registration/session policy | L2, L6 | Unauthenticated requests denied; public self-registration absent. |
| NFR-003 | Docker Compose, host network binding, database network | L6 | Compose inspection confirms 127.0.0.1 app binding and no DB host port. |
| NFR-004 | Secrets Boundary, repository hygiene, logging pipeline | L2, L3, L6 | Secret scan, log redaction, frontend bundle and repository checks. |
| NFR-005 | PostgreSQL, Storage Service, backup/restore operations | L5, L6 | Backup integrity and restore drill. |
| NFR-006 | Job/Event Service; workflow runtime | L4, L6 | Retry, idempotency, fault injection and recovery tests. |
| NFR-007 | Module boundaries and service contracts | All layers | Dependency review; no unauthorized cross-module writes. |
| NFR-008 | REST/OpenAPI, Pydantic schemas, connector contracts | L2, L3 | OpenAPI/schema validation and compatibility tests. |
| NFR-009 | Deployment profiles and provider-neutral adapters | L3, L5, L6 | Reproducible local/Linux deployment; cloud portability review remains future work. |
| NFR-010 | Identity, authorization, tenant/resource ownership | L2, L5, L6 | User/resource isolation tests and architecture review. |
| NFR-011 | Experience shell, responsive UI system | L1 | Desktop/mobile viewport and keyboard interaction checks. |
| NFR-012 | Localization layer and content model | L1, L2, L5 | RU/EN coverage and locale-switch tests. |
| NFR-013 | Experience components and interaction patterns | L1 | WCAG 2.2 AA automated and manual accessibility audit. |
| NFR-014 | CI/CD, test suite, versioning and release controls | L6; all layers | Required CI checks, test evidence, SemVer/release review. |
| NFR-015 | Observability, backup, update and resource profiles | L6 | Operations runbook, backup/restore, monitoring and profile tests. |

## 4. Acceptance criteria traceability — RECONSTRUCTED

| AC | Requirements / components | Evidence artifact |
|---|---|---|
| AC-01 | Approved six layers and ten modules | README architecture baseline; audit baseline comparison. |
| AC-02 | FR/NFR to components, decisions and tests | This matrix plus requirements baseline and ADR registry. |
| AC-03 | Module responsibilities, boundaries, dependencies, ownership | API/data contracts; module boundary review. |
| AC-04 | Versioned interfaces and schemas | API/data contracts; OpenAPI and compatibility checks. |
| AC-05 | Entity ownership and controlled access | Database Ownership Matrix in API/data contracts. |
| AC-06 | Object storage metadata, security and lifecycle | Storage Service Protocol. |
| AC-07 | Job/event reliability and recovery | Background Job/Event Reliability Protocol. |
| AC-08 | Identity, RBAC and future isolation | Security/Infrastructure specification and authorization tests. |
| AC-09 | Agent sandbox, tool scope, approval and audit | Agent Security Specification and threat tests. |
| AC-10 | Secret delivery, rotation, revocation and redaction | Secrets Delivery Specification and leak/redaction tests. |
| AC-11 | Local-first and portable infrastructure profiles | Security/Infrastructure specification and Compose verification. |
| AC-12 | Operations, backup, observability and updates | Operations runbook and restore/monitoring evidence. |
| AC-13 | Integrated architecture acceptance and explicit user approval | AUDIT-04–06, gap register, user acceptance record. |

## 5. Known traceability limitations

1. Requirement wording and AC wording are reconstructed; no original full-text source has been found in the current repository tree.
2. ADR-001–ADR-010 are reconstructed from prior project context; original decision records are absent from the current repository tree.
3. ADR-013, ADR-016, ADR-018–ADR-022, ADR-024, ADR-025 and ADR-027 are not sufficiently evidenced in the available record.
4. This matrix maps design intent; it does not assert all components are implemented in the MVP.
5. The current MVP implements only a subset of the ten modules; planned modules remain architecture components, not delivered product capabilities.

**Disposition:** Initial matrix created. GAP-031 and GAP-032 remain OPEN until independent review, source verification, and AUDIT-03.5 acceptance.

## Reverse mapping

The companion [COMPONENT_REQUIREMENT_TRACEABILITY.md](COMPONENT_REQUIREMENT_TRACEABILITY.md) maps each layer, module, cross-cutting component, data store and interface back to FR/NFR/AC evidence. Together, these files provide initial forward and reverse traceability; both remain subject to Package D review.

## 7. User approval and review boundary — 2026-12-19

The reconstructed requirements and decision provenance used by this matrix are approved under the limitations in [STAGE_01_USER_DECISION_2026-12-19.md](STAGE_01_USER_DECISION_2026-12-19.md). Mapping correctness is not thereby certified. GAP-031 remains OPEN pending independent row-by-row review of forward and reverse mappings, decision anchors, layer/module ownership and evidence paths.