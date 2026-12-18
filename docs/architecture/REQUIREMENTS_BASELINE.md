# AMS Architecture 1.0.0 — Requirements Baseline

**Artifact version:** 0.1.0  
**Status:** USER APPROVED AS RECONSTRUCTED BASELINE — NOT VERBATIM; TRACEABILITY REVIEW OPEN  
**Stage:** 01  
**Historical fidelity:** Identifier ranges FR-001–FR-018, NFR-001–NFR-015, and AC-01–AC-13 are confirmed from prior project records. Their complete original wording was not preserved. The text below is a new reconstruction, not a verbatim historical specification. The user explicitly authorized reconstruction from approved AMS architecture decisions on 2026-12-16.

## 1. Source and decision basis

Confirmed architecture constraints used in this reconstruction:
- Six approved architecture layers and ten approved functional modules; names and order are fixed.
- Local-first initial deployment on the user's Mac with Docker Compose and localhost-only exposure; no LAN/public exposure by default; cloud deferred while portability is retained.
- Data & API package: PostgreSQL, pgvector, Object Storage, REST/OpenAPI, Pydantic.
- Security package: central identity, RBAC, workload identities, sandboxing, approval gates, audit.
- Platform package: React, Next.js, TypeScript, responsive UI, RU/EN, WCAG 2.2 AA.
- Engineering package: contract-first design, test layers, quality gates, SemVer, controlled CI/CD.
- Operations package: local observability, backup/DR, controlled updates, resource profiles.
- User-approved decisions recoverable from prior context: personal infrastructure initially for one owner with future multi-user expansion (ADR-011); internet access restricted to authenticated users, with no public registration (ADR-012); hybrid AI execution was approved, but its exact ADR number and original text remain unverified.

The full original requirement descriptions, priorities, verification methods, and original AC texts are unavailable in the current canonical repository inventory. This artifact preserves the known ID ranges and makes the reconstruction explicit.

## 2. Functional requirements — RECONSTRUCTED

| ID | Reconstructed requirement | Primary module / layer | Verification intent |
|---|---|---|---|
| FR-001 | The system shall provide a unified workspace dashboard and navigation across the approved AMS modules. | Experience / Application | Dashboard exposes all ten modules and their availability/status. |
| FR-002 | AI Academy shall organize courses, lessons, bilingual learning content, learning sequences, and learner progress. | AI Academy | Catalogue, lesson retrieval, localization, and progress behavior are tested. |
| FR-003 | Prompt Lab shall allow users to create, organize, retrieve, edit, version, and evaluate reusable prompts. | Prompt Lab | Prompt lifecycle and persistence are tested. |
| FR-004 | Knowledge Hub shall capture, organize, search, retrieve, and reference durable knowledge assets and source material. | Knowledge Hub | CRUD, search/retrieval, metadata, and provenance are tested. |
| FR-005 | Model Intelligence shall maintain comparable information about supported AI models/providers and their relevant capabilities and constraints. | Model Intelligence | Model records and comparison output have source and freshness metadata. |
| FR-006 | Development Studio shall support structured software-development work with project context, code artifacts, and engineering workflows. | Development Studio | A representative development workflow can be executed and its artifacts retained. |
| FR-007 | Agent Lab shall define, configure, execute, monitor, and review agents under explicit identity and permission boundaries. | Agent Lab | Agent runs enforce identity, tool scope, sandbox, approval, and audit controls. |
| FR-008 | Automation Center shall define and operate repeatable workflows using supported triggers, schedules, tasks, and approval steps. | Automation Center | Workflow lifecycle, run state, failure handling, and approval gates are tested. |
| FR-009 | Research Lab shall support structured research, evidence collection, source tracking, synthesis, and review. | Research Lab | Research artifacts preserve source references and distinguish evidence from inference. |
| FR-010 | Engineering Framework shall provide reusable engineering standards, specifications, templates, quality gates, and architecture practices. | Engineering Framework | A project artifact can be reviewed against versioned standards. |
| FR-011 | AI Radar shall monitor relevant AI developments and maintain attributable, time-aware intelligence items. | AI Radar | Items expose source, publication/observation date, and review status. |
| FR-012 | The AI integration layer shall support hybrid execution across configured local and remote AI capabilities through a controlled gateway. | AI Integration | Routing, provider selection, policy enforcement, and failure behavior are testable. |
| FR-013 | The system shall integrate external tools and services through explicit, permission-scoped connector interfaces. | AI Integration / Application | Connector authorization, scopes, errors, and revocation are testable. |
| FR-014 | The system shall provide centralized identity and role-based authorization, initially supporting one owner and allowing controlled future multi-user expansion. | Application / Security | Unauthenticated and unauthorized requests are denied; roles are enforced. |
| FR-015 | The system shall persist structured data and support vector and object-storage capabilities through defined service boundaries. | Knowledge & Data | Persistence, ownership, retrieval, and storage access are tested. |
| FR-016 | The system shall execute asynchronous jobs and event-driven work with observable state and defined reliability behavior. | Agent & Workflow / Infrastructure | Job lifecycle, retry, idempotency, failure, and recovery are tested. |
| FR-017 | The system shall record security-relevant actions and operational events with sufficient observability for diagnosis and audit. | Infrastructure & Operations | Logs/events are correlated, access-controlled, and do not expose secrets. |
| FR-018 | The system shall provide controlled system configuration, maintenance, backup, restore, and update capabilities. | Infrastructure & Operations | Configuration, backup/restore, and update procedures are documented and verified. |

## 3. Non-functional requirements — RECONSTRUCTED

| ID | Reconstructed requirement | Verification intent |
|---|---|---|
| NFR-001 | Security shall be designed in layers, applying least privilege, explicit trust boundaries, and secure defaults. | Security review and negative authorization tests. |
| NFR-002 | All network-accessible application functions shall require authenticated access; public self-registration shall not be enabled. | Authentication and access-control tests. |
| NFR-003 | The initial deployment shall remain local-first and localhost-only, without default LAN or public exposure. | Compose/configuration inspection and host exposure checks. |
| NFR-004 | Sensitive data and secrets shall not be committed to source control, exposed in client code, or written to ordinary logs. | Secret scanning and log/error-path review. |
| NFR-005 | The architecture shall preserve data integrity and provide defined backup and recovery procedures. | Restore drill and consistency checks. |
| NFR-006 | Critical workflows shall define failure handling, retry boundaries, idempotency, and recoverability. | Fault-injection and retry/idempotency tests. |
| NFR-007 | The architecture shall be modular, with explicit ownership and contract-first interfaces. | Dependency and contract review. |
| NFR-008 | APIs and integrations shall be documented, versioned, and validated with typed schemas. | OpenAPI/schema validation and compatibility tests. |
| NFR-009 | The platform shall remain portable beyond the initial Mac deployment to Linux/home-server environments and a future approved cloud profile. | Reproducible deployment and environment checks. |
| NFR-010 | The system shall support controlled growth from one owner to future multi-user use without weakening isolation or authorization. | Architecture review and role/isolation tests. |
| NFR-011 | User-facing workflows shall be responsive and usable across supported desktop and mobile viewports. | Responsive UI test matrix. |
| NFR-012 | The user experience and learning content shall support Russian and English. | Locale coverage and language-switch tests. |
| NFR-013 | The target platform experience shall conform to WCAG 2.2 AA. | Automated accessibility checks plus manual review. |
| NFR-014 | Changes shall pass layered automated quality gates and use controlled CI/CD and semantic versioning. | CI evidence, test coverage, release/version review. |
| NFR-015 | Operations shall provide local observability, controlled updates, and documented resource profiles. | Operational review, monitoring checks, and profile validation. |

## 4. Acceptance criteria — RECONSTRUCTED

The original AC-01–AC-13 wording was not preserved. The following criteria are reconstructed from approved architecture decisions and the requirements above.

| ID | Reconstructed acceptance criterion | Objective evidence |
|---|---|---|
| AC-01 | The architecture contains exactly the six approved layers and ten approved modules in the approved order. | Baseline comparison and AUDIT-03.1 result. |
| AC-02 | All FR-001–FR-018 and NFR-001–NFR-015 are mapped to architecture components, decisions, and verification methods. | Complete requirements-to-component traceability matrix. |
| AC-03 | Every module has a defined responsibility, boundary, dependency set, and accountable data/API ownership. | Module boundary and dependency matrix; API/data ownership review. |
| AC-04 | Cross-module and external interfaces use documented, versioned contracts with typed validation and defined errors. | Module API Contracts matrix and OpenAPI/schema validation. |
| AC-05 | Each persistent data entity and storage class has an authoritative owner and controlled access path. | Database Ownership Matrix and storage protocol. |
| AC-06 | File/object storage behavior defines metadata, access control, lifecycle, integrity, and failure handling. | Storage Service Protocol and test plan. |
| AC-07 | Background jobs and events define delivery, retries, idempotency, failure handling, observability, and recovery. | Reliability protocol and representative failure/retry tests. |
| AC-08 | Identity and authorization enforce authenticated-only access, RBAC, least privilege, and the approved single-owner-to-multi-user evolution path. | Security specification and positive/negative authorization tests. |
| AC-09 | Agent execution is bounded by workload identity, scoped permissions, sandboxing, human approval gates, and audit records. | Agent Security Specification and security test cases. |
| AC-10 | Secrets have a documented secure delivery, rotation, revocation, redaction, and local-development lifecycle. | Secrets Delivery Specification and secret-exposure checks. |
| AC-11 | Infrastructure profiles specify services, resources, network exposure, persistence, and portability; the default profile remains local-first and localhost-only. | Infrastructure Profiles and Compose/configuration verification. |
| AC-12 | Backup/restore, observability, controlled updates, and operational recovery are documented and testable. | Operations runbook and restore/monitoring evidence. |
| AC-13 | Architecture artifacts are mutually consistent, all gaps have evidence-backed dispositions, and final audits pass before explicit Stage 01 acceptance. | AUDIT-04–06 reports, gap register, and user acceptance record. |

## 5. Traceability and open limitations

- FR/NFR text above is RECONSTRUCTED, not verbatim historical text.
- AC-01–AC-13 text above is RECONSTRUCTED, not verbatim historical text.
- The full source documents and exact wording remain unavailable until recovered.
- ADR-011 and ADR-012 have approval evidence in prior project context; source files and exact original texts still need verification.
- Hybrid AI execution is an approved decision in prior context, but its ADR number and exact wording are UNKNOWN here.
- ADR-013–ADR-027 must be checked individually; no approval is inferred from numbering.
- Priorities, owners, and quantitative SLOs were not preserved and are intentionally not invented.

## 6. Required review

Package A must review every reconstructed statement against prior approved decisions and confirm or revise each mapping. Package D must independently review this baseline during AUDIT-04–06. This artifact does not close GAP-031 or GAP-032 until evidence review is complete.

## 7. User approval — 2026-12-19

The user approved this requirements and acceptance baseline as reconstructed working text, not verbatim historical source. Preserve all RECONSTRUCTED labels and unknown historical wording. This approval does not certify the traceability matrices or implementation evidence. See [Stage 01 user decision record](STAGE_01_USER_DECISION_2026-12-19.md).