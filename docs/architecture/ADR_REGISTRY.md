# AMS Architecture Decision Registry — ADR-001–ADR-027

**Registry version:** 0.1.0  
**Status:** USER-APPROVED RECONSTRUCTED / PARTIALLY VERIFIED PROVENANCE DISPOSITION — SOURCE LIMITATIONS RETAINED  
**Stage:** 01 — IN_PROGRESS / NOT COMPLETE  
**Historical fidelity:** The user authorized reconstruction of ADR-001–ADR-010 from confirmed AMS decisions on 2026-12-16. These entries are newly written summaries, not recovered original ADR documents. Exact original rationale, alternatives, dates, and decision text were not preserved. Never represent them as verbatim history.

## 1. Decision status vocabulary

- **ACCEPTED (approval evidence in prior project context):** a user-approved direction is recorded in prior project continuity; the original ADR file still needs archival recovery if not present.
- **SUPERSEDED:** a later accepted decision explicitly replaces the earlier direction.
- **PROPOSED / OPEN:** discussed or drafted but not approved; must not be treated as binding.
- **RECONSTRUCTED:** descriptive text was recreated under the user's explicit authorization; this label describes provenance, not approval.
- **UNVERIFIED:** available context does not establish the decision's exact text or approval state.

## 2. Reconstructed ADR-001–ADR-010

| ADR | Reconstructed title | Reconstructed decision / direction | Status evidence | Supersession / relation |
|---|---|---|---|---|
| ADR-001 | Modular Monolith | Begin with a modular monolith and explicit module boundaries; avoid premature distributed services while retaining future extraction options. | RECONSTRUCTED; accepted direction recorded in prior context through ADR-026. | ADR-026 is the later confirmation/implementation anchor. |
| ADR-002 | Cloud-First / Portable Deployment | Initial direction favored cloud-first deployment while preserving portability. | RECONSTRUCTED; historical direction is recorded as superseded. | SUPERSEDED by ADR-015 Local-First, Portable by Design. |
| ADR-003 | Python + TypeScript Technology Stack | Use Python for backend/API and TypeScript-oriented web technology for frontend/platform work. | RECONSTRUCTED; ACCEPTED direction recorded in prior context. | Exact version constraints belong to implementation baselines, not this summary. |
| ADR-004 | PostgreSQL as Primary Database | Use PostgreSQL as the primary relational data store, with vector and object-storage capabilities defined at architecture boundaries. | RECONSTRUCTED; ACCEPTED direction recorded via later ADR-014. | ADR-014 is the later data-platform decision anchor. |
| ADR-005 | Central Model Gateway | Route model/provider interaction through a controlled gateway rather than coupling modules directly to individual providers. | RECONSTRUCTED; ACCEPTED direction recorded via ADR-017. | ADR-017 is the later gateway decision anchor. |
| ADR-006 | Evaluation-First AI Quality | Evaluate AI outputs and system behavior with explicit criteria and evidence; avoid treating fluent output as proof of correctness. | RECONSTRUCTED; ACCEPTED direction recorded in prior context. | Exact evaluation framework and metrics remain to be verified. |
| ADR-007 | Human Approval for Consequential Actions | Require human approval for consequential external or irreversible actions; retain human authority over agent execution. | RECONSTRUCTED; ACCEPTED direction recorded via ADR-023. | ADR-023 is the later approval-control decision anchor. |
| ADR-008 | Markdown and Git as Documentation Source | Keep canonical project specifications and knowledge artifacts in version-controlled, reviewable Markdown where appropriate. | RECONSTRUCTED; ACCEPTED direction recorded in prior context. | Must remain consistent with PCS as continuity source. |
| ADR-009 | Gradual RAG and Knowledge Graph Adoption | Introduce retrieval-augmented generation and graph capabilities incrementally as evidence and use cases justify them. | RECONSTRUCTED; PROPOSED / OPEN in prior context. | No approval inferred. |
| ADR-010 | n8n Workflow Automation | Consider n8n as an optional workflow integration/orchestration capability, not a mandatory core dependency. | RECONSTRUCTED; PROPOSED / OPTIONAL in prior context. | No approval inferred. |

### Required interpretation

The reconstructed summaries above preserve known decision directions and statuses only. They do not reconstruct unsupported details such as exact decision dates, full rationale, considered alternatives, consequences, implementation owners, or original author wording. Those fields remain UNKNOWN until recovered from authoritative history.

## 3. ADR-011–ADR-027 verification register

The following register reflects only approval anchors explicitly recoverable from prior project context. The current canonical mvp/bootstrap repository tree contains no individual ADR source files or an ADR registry, so source-level verification is incomplete.

| ADR | Known decision anchor | Current status | Evidence / limitation |
|---|---|---|---|
| ADR-011 | Target Usage Model — personal infrastructure initially for one owner, with future multi-user expansion | ACCEPTED (prior-context evidence) / source file unverified | User-approved decision recorded in prior context; exact original wording/file unavailable in current repo tree. |
| ADR-012 | Network Access Model — internet access restricted to authenticated users; no public self-registration | ACCEPTED (prior-context evidence) / source file unverified | User-approved decision recorded in prior context; exact original wording/file unavailable in current repo tree. |
| ADR-013 | Authentication Model | RECONSTRUCTED title from prior context; decision details/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-014 | Data Storage Architecture | RECONSTRUCTED title from prior context; PostgreSQL/data-platform direction recorded | Exact scope, status transitions and full wording require source recovery. |
| ADR-015 | Infrastructure Strategy — Local-First, Portable by Design | ACCEPTED direction recorded in prior context / source file unverified | Supersedes ADR-002; current README confirms local-first Mac/Docker/localhost baseline and portability. |
| ADR-016 | Local Network Access | RECONSTRUCTED title from prior context; localhost-only/no-LAN/no-public-access constraint confirmed | Exact original wording and whether separately approved from ADR-015 require source recovery. |
| ADR-017 | AI Model Execution | RECONSTRUCTED title from prior context; hybrid AI execution direction recorded | Exact decision number, scope and full approval wording require source recovery. |
| ADR-018 | Managed Data Disclosure | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-019 | Data Classification | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-020 | Backup & Disaster Recovery | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-021 | Secrets Management | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-022 | Observability | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-023 | Agent Autonomy | RECONSTRUCTED title from prior context; human approval gates and constrained autonomy are confirmed security principles | Exact scope, status and full original wording require source recovery. |
| ADR-024 | Plugin Architecture | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-025 | Update & Versioning | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |
| ADR-026 | Application Architecture | ACCEPTED modular-monolith direction recorded in prior context / source file unverified | Supports ADR-001; exact original text requires source recovery. |
| ADR-027 | Inter-Module Communication | RECONSTRUCTED title from prior context; decision/status unverified | No canonical ADR file or exact approval record in current repo tree. |

## 4. Consistency rules

1. ADR-002 must remain marked SUPERSEDED; ADR-015 is the current deployment direction.
2. ADR-001 and ADR-026 must be represented as related, not contradictory, until the original ADR-026 text is recovered.
3. ADR-004 and ADR-014 must be represented as related data-platform decisions; do not invent the scope of ADR-014 beyond its known anchor.
4. ADR-005 and ADR-017 must be represented as related gateway decisions.
5. ADR-007 and ADR-023 must be represented as related human-approval decisions.
6. ADR-009 and ADR-010 remain proposals; they must not silently become implementation mandates.
7. The six approved architecture layers and ten approved modules remain unchanged.

## 5. Evidence required to close ADR verification

- Recover original ADR files/commits or a user-approved canonical ADR source for ADR-011–ADR-027.
- Verify exact titles, dates, status transitions, supersession links, rationale, alternatives, and consequences.
- Reconcile each accepted decision with requirements, module contracts, security, infrastructure, and roadmap.
- Update this register with source links and commit IDs; do not overwrite reconstructed history with guessed text.

**Disposition:** ADR-001–ADR-010 reconstructed under explicit user authorization. ADR-011/012 and the known anchors ADR-014/015/017/023/026 have partial prior-context evidence but lack canonical source files in the current repo tree. ADR-013 and ADR-018–022/024/025/027 have reconstructed titles but unverified decision text/status. ADR-016 has a known local-network-access constraint but its separate ADR approval record remains unverified. AUDIT-03.5 cannot receive a full PASS on this evidence set.

## 6. Approved architecture package decisions (not individual ADR records)

The following user-approved package decision is recorded separately from the numbered ADR registry:

| Package | User approval | Approved direction | ADR identifier |
|---|---|---|---|
| Stage 01 Package 3 — Platform Architecture | Explicitly approved "в предложенной конфигурации" on 2026-12-16 | React + Next.js + TypeScript; REST/OpenAPI platform direction | No ADR identifier was present in the retrieved approval record; do not invent one. |

The Library AI Academy 1.0 Architecture Proposal recommends retaining Vanilla HTML/CSS/JavaScript. That recommendation is superseded for target platform architecture by the approved Package 3 decision. The current Vanilla MVP is a legacy implementation baseline; migration planning belongs to Stage 05 / implementation stages.

This package approval is not an ADR number and must not be retroactively assigned one without source evidence.


## 7. User-approved provenance disposition — 2026-12-19

The user approved ADR-001–ADR-010 as reconstructed records and ADR-011–ADR-027 only to the extent of supported recovered titles/anchors. Unavailable original wording, rationale, alternatives, dates and statuses remain UNKNOWN. This does not establish canonical source verification or invent approval states. See [Stage 01 user decision record](STAGE_01_USER_DECISION_2026-12-19.md).