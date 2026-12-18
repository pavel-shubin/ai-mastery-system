# AMS Architecture 1.0.0 — Reverse Component-to-Requirement Traceability

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED RECONSTRUCTED BASELINE MAPPING — INDEPENDENT ROW REVIEW OPEN  
**Related gap:** GAP-031  
**Companion:** COMPONENT_TRACEABILITY.md (requirement-to-component direction)

This reverse matrix starts from each approved architecture component and maps it back to requirements, acceptance criteria and expected evidence. It is designed to make the initial traceability bidirectional. It does not claim all target components are implemented.

## 1. Layer-to-requirement traceability

| Layer | Requirements | Acceptance criteria | Evidence / boundary |
|---|---|---|---|
| L1 Experience | FR-001, FR-002, FR-003, FR-006, FR-009, FR-010; NFR-011, NFR-012, NFR-013 | AC-01, AC-02, AC-03, AC-13 | Experience shell, navigation, learning reader, prompt/research/spec presentation; responsive, RU/EN and WCAG verification. |
| L2 Application | FR-001–FR-018 where module/API/business rules apply; NFR-001, NFR-002, NFR-007, NFR-008, NFR-010, NFR-012 | AC-02, AC-03, AC-04, AC-05, AC-08, AC-13 | Module services, API contracts, identity integration, authorization and orchestration boundaries. |
| L3 AI Integration | FR-003, FR-005, FR-006, FR-007, FR-009, FR-012, FR-013; NFR-001, NFR-004, NFR-008 | AC-04, AC-09, AC-10 | Model Gateway, provider adapters, connector interfaces, policy/secret boundaries and evaluation. |
| L4 Agent & Workflow | FR-007, FR-008, FR-016, FR-017; NFR-001, NFR-006 | AC-07, AC-09, AC-12 | Agent runtime, automation workflows, job/event service, approvals, retries and audit. |
| L5 Knowledge & Data | FR-002, FR-003, FR-004, FR-005, FR-009, FR-010, FR-011, FR-015; NFR-005, NFR-007, NFR-010, NFR-012 | AC-02, AC-05, AC-06, AC-08 | PostgreSQL, pgvector, object storage, provenance, data ownership, localization and lifecycle. |
| L6 Infrastructure & Operations | FR-012–FR-018; NFR-001–NFR-010, NFR-014, NFR-015 | AC-04, AC-07, AC-08, AC-09, AC-10, AC-11, AC-12 | Runtime, network, secrets, deployment, monitoring, audit, backup/restore, updates and recovery. |

## 2. Module-to-requirement traceability

| Module | Primary requirements | Supporting NFRs | Acceptance criteria | Evidence artifact |
|---|---|---|---|---|
| M1 AI Academy | FR-002 | NFR-011, NFR-012, NFR-013 | AC-02, AC-03, AC-05, AC-13 | AI_ACADEMY_ARCHITECTURE_TRACEABILITY.md; API/data matrices; MVP acceptance matrix. |
| M2 Prompt Lab | FR-003 | NFR-007, NFR-008, NFR-014 | AC-03, AC-04, AC-05 | MODULE_API_CONTRACTS.md; current Prompt Lab CRUD API smoke test. |
| M3 Knowledge Hub | FR-004 | NFR-001, NFR-004, NFR-005, NFR-007, NFR-008 | AC-03, AC-04, AC-05, AC-06 | MODULE_API_CONTRACTS.md; DATA_OWNERSHIP_MATRIX.md; storage protocol. |
| M4 Model Intelligence | FR-005 | NFR-004, NFR-007, NFR-008 | AC-03, AC-04 | MODULE_API_CONTRACTS.md; model metadata/provenance requirements. |
| M5 Development Studio | FR-006 | NFR-001, NFR-007, NFR-009, NFR-014 | AC-03, AC-04, AC-09 | MODULE_API_CONTRACTS.md; sandbox/security boundaries. |
| M6 Agent Lab | FR-007 | NFR-001, NFR-004, NFR-006 | AC-03, AC-07, AC-08, AC-09, AC-10 | SECURITY_CONTROL_MATRIX.md; API/data contracts. |
| M7 Automation Center | FR-008 | NFR-001, NFR-006, NFR-014, NFR-015 | AC-03, AC-07, AC-09, AC-12 | API_DATA_RELIABILITY.md; MODULE_API_CONTRACTS.md. |
| M8 Research Lab | FR-009 | NFR-005, NFR-007, NFR-008, NFR-012 | AC-03, AC-04, AC-05 | MODULE_API_CONTRACTS.md; DATA_OWNERSHIP_MATRIX.md. |
| M9 Engineering Framework | FR-010 | NFR-007, NFR-008, NFR-014 | AC-03, AC-04, AC-13 | MODULE_API_CONTRACTS.md; standards/templates versioning. |
| M10 AI Radar | FR-011 | NFR-007, NFR-008, NFR-015 | AC-03, AC-04, AC-12 | MODULE_API_CONTRACTS.md; source/freshness provenance requirements. |

## 3. Cross-cutting component traceability

| Component | Primary requirements | Supporting NFRs | Acceptance criteria | Ownership / boundary |
|---|---|---|---|---|
| Identity & Access / RBAC | FR-007, FR-013, FR-014 | NFR-001, NFR-002, NFR-010 | AC-08, AC-09 | Platform-owned identity authority; server-side authorization for agent execution, permission-scoped connectors and user access. |
| API Gateway / Application API | FR-001–FR-018 as exposed by module APIs | NFR-007, NFR-008 | AC-02, AC-03, AC-04 | Shared versioned REST/OpenAPI interface, typed schemas and module-owned authorization contracts. |
| Model Gateway | FR-005, FR-012, FR-013 | NFR-001, NFR-004, NFR-008 | AC-04, AC-10 | Central provider routing and server-side credential boundary. |
| Storage Service | FR-004, FR-006, FR-009, FR-015 | NFR-001, NFR-005, NFR-007 | AC-05, AC-06 | Provider-neutral object operations; metadata ownership separated from bytes for knowledge, development and research artifacts. |
| Job/Event Service | FR-008, FR-016 | NFR-006, NFR-015 | AC-07, AC-12 | Durable state, idempotency, retry, dead-letter and correlation. |
| Secrets Boundary | FR-012, FR-013, FR-018 | NFR-001, NFR-004 | AC-08, AC-10, AC-11 | Restricted injection, rotation, revocation and redaction. |
| Observability & Audit | FR-017, FR-018 | NFR-001, NFR-004, NFR-015 | AC-09, AC-12 | Restricted audit/operations ownership; secret-safe events. |
| Deployment & Operations | FR-018 | NFR-003, NFR-005, NFR-009, NFR-014, NFR-015 | AC-11, AC-12 | Local-first Compose baseline, persistence, backups, updates and recovery. |
| Evaluation Service / Quality Gates | FR-006, FR-009, FR-017 | NFR-006, NFR-014 | AC-07, AC-09, AC-13 | Evidence-based AI and engineering quality controls. |

## 4. Data store and interface traceability

| Store / interface | Requirements | Acceptance criteria | Evidence |
|---|---|---|---|
| PostgreSQL relational store | FR-002–FR-011, FR-014–FR-018; NFR-005, NFR-007, NFR-010, NFR-015 | AC-03, AC-05, AC-08, AC-12 | DATA_OWNERSHIP_MATRIX.md; verified MVP tables plus target module-owned relational metadata and lifecycle. |
| pgvector index | FR-004, FR-009, FR-015; NFR-005 | AC-05, AC-06 | API_DATA_RELIABILITY.md; Knowledge Hub retrieval boundary. |
| Object Storage | FR-004, FR-006, FR-009, FR-015; NFR-005 | AC-05, AC-06 | Storage Service Protocol; DATA_OWNERSHIP_MATRIX.md. |
| REST/OpenAPI | FR-001–FR-018 as exposed by module APIs; NFR-008 | AC-02, AC-04 | MODULE_API_CONTRACTS.md; generated OpenAPI verification plan. |
| Job/event interface | FR-008, FR-016, FR-017; NFR-006 | AC-07, AC-12 | API_DATA_RELIABILITY.md. |
| Git/Markdown specifications | FR-010, FR-018; NFR-007, NFR-014 | AC-02, AC-13 | ADR_REGISTRY.md; requirements and architecture artifacts; PCS. |

## 5. Bidirectional coverage summary

- Every reconstructed FR identifier has at least one primary component/layer mapping in COMPONENT_TRACEABILITY.md.
- Every reconstructed NFR identifier has at least one cross-cutting component/layer mapping.
- Every reconstructed AC identifier has a supporting artifact or an explicit open evidence gap.
- Every approved layer and all ten modules map back to requirement IDs in this reverse matrix.
- Cross-cutting services, data stores and interfaces map back to requirements and AC evidence.
- Where a component is proposed or not implemented, that status is explicit; no implementation is inferred from an architecture mapping.

## 6. Open traceability findings

1. Requirement and AC wording is reconstructed, not verbatim historical source.
2. Original ADR source files are absent; some decision statuses remain unverified.
3. Proposed interfaces/data stores/security controls require review and approval.
4. Physical MVP schema mapping is in DATA_OWNERSHIP_MATRIX.md; the target data model remains broader than current implementation.
5. Bidirectional mappings are initial and require independent review by Package D.

**Disposition:** Reverse traceability matrix added. GAP-031 has complete initial forward and reverse mapping drafts; it remains OPEN until independent review and source/provenance findings are dispositioned.

## 7. User approval and review boundary — 2026-12-19

The reconstructed requirements and decision provenance used by this reverse matrix are approved under the limitations in [STAGE_01_USER_DECISION_2026-12-19.md](STAGE_01_USER_DECISION_2026-12-19.md). Mapping correctness is not thereby certified. GAP-031 remains OPEN pending independent row-by-row review of forward and reverse mappings, decision anchors, layer/module ownership and evidence paths.