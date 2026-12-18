# AMS Architecture 1.0.0 — API, Data and Reliability Contracts

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED ARCHITECTURE PRINCIPLES — DETAILED CONTRACTS / VERIFICATION OPEN  
**Gaps:** GAP-033, GAP-034, GAP-035, GAP-036

This working proposal is derived from the approved Data & API package (PostgreSQL, pgvector, Object Storage, REST/OpenAPI, Pydantic), the fixed six-layer/ten-module baseline, and the approved contract-first engineering principle. It is not a recovered historical specification and does not make new decisions approved.

## 1. Module API Contracts — GAP-033

### 1.1 Contract principles

1. Each module owns its public application resources and business rules.
2. Cross-module interaction uses documented application/service contracts; modules must not write directly to another module's tables.
3. Public HTTP APIs use REST under the versioned /api/v1 namespace, with OpenAPI documentation and Pydantic request/response validation.
4. Internal contracts define caller, owner, input/output schema, authorization scope, error behavior, idempotency, and compatibility policy.
5. API contracts must not expose database implementation details or secrets.
6. Breaking changes require a new contract/API version or an explicitly approved migration plan.
7. Long-running work returns a job/run identifier and observable state rather than holding an HTTP request open indefinitely.

### 1.2 Contract matrix

| Module | Primary owned API/resource area | Key dependencies | Contract boundary |
|---|---|---|---|
| AI Academy | Courses, lessons, learning paths, progress | Identity, Knowledge & Data | Learning content and progress; no direct access to other module tables. |
| Prompt Lab | Prompts, prompt versions, evaluations | Identity, AI Integration, Knowledge Hub | Prompt assets and evaluation records. |
| Knowledge Hub | Knowledge items, documents, metadata, search/retrieval | Storage, vector index, Identity | Source-of-truth for knowledge metadata and retrieval contracts. |
| Model Intelligence | Provider/model catalogue and capability metadata | AI Integration, external source adapters | Model metadata and provider capability records; freshness/provenance required. |
| Development Studio | Development projects, workspaces, artifacts | Knowledge Hub, Engineering Framework, AI Integration | Project and code-workspace operations; execution requires scoped permissions. |
| Agent Lab | Agent definitions, runs, tool permissions, run logs | Identity, AI Integration, Automation Center | Agent lifecycle and controlled tool execution. |
| Automation Center | Workflow definitions, triggers, runs, schedules | Agent Lab, event/job service | Workflow lifecycle and run state; external effects require policy/approval. |
| Research Lab | Research projects, evidence items, synthesis artifacts | Knowledge Hub, AI Integration, Model Intelligence | Research artifacts with source provenance and review state. |
| Engineering Framework | Standards, templates, specifications, quality gates | Knowledge Hub, Development Studio | Versioned engineering artifacts and validation contracts. |
| AI Radar | Intelligence items, sources, monitoring rules | Research Lab, Model Intelligence, Automation Center | Time-aware intelligence records and source attribution. |

### 1.3 Common API behavior — PROPOSED

- Use a consistent JSON representation and stable resource identifiers.
- Validate all request bodies and query parameters.
- Return a consistent error structure with machine-readable code, human-readable message, and correlation/request identifier.
- Use pagination for potentially unbounded collections.
- Apply explicit authorization at every resource boundary.
- Record audit events for security-relevant and consequential operations.
- Require idempotency keys for retried requests that can create external effects or duplicate work.
- Define timeouts and cancellation semantics for long-running operations.
- Document rate limits and quotas when external providers or expensive workloads are involved.

A canonical error schema, pagination schema, and exact API naming convention remain to be reviewed and approved.

## 2. Database Ownership Matrix — GAP-034

### 2.1 Ownership rules — PROPOSED

- A module is the authoritative writer for its domain entities.
- Other modules consume data through service contracts, read models, or explicitly approved shared reference data.
- Foreign keys may enforce relational integrity but do not grant cross-module write authority.
- Shared identity, authorization, audit, job, and integration primitives require explicit platform ownership.
- Data ownership must include creation, update, deletion, retention, export, and recovery responsibilities.

### 2.2 Initial ownership matrix — DERIVED

| Data domain / entity family | Authoritative owner | Consumers / access rule |
|---|---|---|
| User identity, roles, grants, sessions | Identity & Access platform service | All modules via identity/authorization contracts. |
| Courses, lessons, learning paths, progress | AI Academy | Other modules consume through read/service contracts only. |
| Prompts, versions, evaluation records | Prompt Lab | Agent Lab, Development Studio, and Research Lab via prompt contracts. |
| Knowledge item metadata and source references | Knowledge Hub | All modules via search/retrieval contracts. |
| Binary files and object metadata | Storage service (platform-owned) | Modules request access through storage protocol; no direct bucket access by default. |
| Model/provider catalogue | Model Intelligence | AI Integration consumes capability/configuration metadata. |
| Provider credentials and routing policy | AI Integration / Secrets service boundary | Never exposed to ordinary module data models or client code. |
| Development workspaces and project artifacts | Development Studio | Engineering Framework and Agent Lab via explicit contracts. |
| Agent definitions and execution records | Agent Lab | Automation Center may orchestrate through Agent Lab API. |
| Workflow definitions and execution state | Automation Center | Agent Lab and platform job service through contracts. |
| Research projects and evidence collections | Research Lab | Knowledge Hub may index approved outputs. |
| Standards, templates, engineering specifications | Engineering Framework | Other modules consume versioned published artifacts. |
| AI intelligence items and monitoring rules | AI Radar | Research Lab and Model Intelligence via contracts. |
| Background job/event envelopes and delivery state | Platform job/event service | Domain modules publish/consume only through service contracts. |
| Audit events and operational telemetry | Platform operations/security service | Restricted read access for authorized operators. |

Exact table names, schema boundaries, retention periods, and multi-tenant partitioning strategy require review.

## 3. Storage Service Protocol — GAP-035

### 3.1 Logical interface — PROPOSED

A provider-neutral storage service should support operations equivalent to:
- Store an object with metadata and policy, returning a stable object reference.
- Retrieve an object using an authorization context, preferably as a stream or temporary access grant.
- Read metadata without downloading object bytes.
- Delete an object only after authorization and retention checks.
- List objects only where listing is explicitly authorized.

The exact method names and wire protocol are proposals, not approved contracts.

### 3.2 Required metadata

Each stored object should have a stable object identifier, owning module/domain reference, media type, byte size, checksum, creation time, sensitivity label, retention/deletion policy, version metadata where required, provenance, uploader/service identity, and access-control reference.

### 3.3 Security and lifecycle

- Keep object bytes outside the relational database; keep authoritative metadata and ownership references in PostgreSQL.
- Use least-privilege service identities and short-lived access grants where supported.
- Validate content type, size, filename, and checksum; do not trust client-supplied metadata.
- Apply malware/content scanning where the threat model requires it.
- Define retention, legal hold, deletion, backup, and restore behavior before production use.
- Prevent public object access by default.
- Keep storage provider credentials in the secrets boundary, never in browser code or repository files.

### 3.4 Initial deployment compatibility

The local-first Docker profile must use a storage implementation that can run locally or be substituted without changing module contracts. Exact provider/implementation is UNKNOWN / TO BE APPROVED. The MVP may continue using existing PostgreSQL-backed application records until a separately approved storage slice is implemented.

## 4. Background Job / Event Reliability Protocol — GAP-036

### 4.1 Job lifecycle — PROPOSED

Accepted → queued → running → succeeded / failed / cancelled.

A job record should include stable ID, type/version, owner module, input reference (not secret values), correlation ID, idempotency key, attempt count, timestamps, current status, and safe error classification.

### 4.2 Reliability requirements

- Define delivery semantics per job type; do not claim exactly-once execution.
- Assume at-least-once delivery where a broker/queue can redeliver.
- Make handlers idempotent using a stable operation key and persisted completion state.
- Use bounded retries with exponential backoff and jitter for transient failures.
- Do not retry permanent validation, authorization, or policy failures.
- After retry exhaustion, move work to an inspectable failed/dead-letter state.
- Support cancellation where safe and define what cancellation means for an in-flight external operation.
- Define ordering only for workflows that explicitly require it.
- Record job state transitions and expose correlation IDs for diagnosis.
- Use transactional outbox/inbox patterns if database writes and event publication must be atomic; adoption is a proposal requiring implementation review.
- Consequential external actions must pass the applicable human approval gate before dispatch.

### 4.3 Event envelope — PROPOSED

Minimum fields: event ID, event type, schema version, occurred-at timestamp, producer, aggregate ID, correlation ID, causation ID, data reference, and classification. Event payloads should reference sensitive/binary data rather than duplicate it.

### 4.4 Open design decisions

Queue/broker technology, persistence model, scheduling engine, retry limits, retention, dead-letter tooling, and quantitative delivery objectives remain UNKNOWN / TO BE APPROVED. Do not introduce a broker or distributed infrastructure into the initial local MVP without a justified requirement and explicit approval.

## 5. Required verification

- API contract/schema validation and backward-compatibility tests.
- Cross-module authorization and ownership tests.
- Storage access-control, checksum, lifecycle, and recovery tests.
- Job idempotency, duplicate delivery, retry, permanent failure, cancellation, and recovery tests.
- Audit and correlation checks without secret leakage.

## 6. Gap disposition

GAP-033–GAP-036 remain OPEN until the user reviews and approves the relevant proposals, exact contracts are versioned, and verification evidence is recorded.

## Detailed contract artifacts

- [Module API Contract Catalogue](MODULE_API_CONTRACTS.md) expands GAP-033 with proposed route/resource surfaces, ownership, dependencies, authorization scopes, and common contract rules.
- [Data Ownership and Lifecycle Matrix](DATA_OWNERSHIP_MATRIX.md) expands GAP-034 with entity families, write authority, consumers, storage class, and lifecycle responsibility.

Both are DERIVED / PROPOSED. They do not represent implemented endpoints or approved physical schemas beyond the existing MVP routes and tables.


## 7. User approval boundary — 2026-12-19

The user approved the module API ownership boundaries, contract-first REST/OpenAPI/Pydantic direction, single authoritative writer per domain, provider-neutral storage boundary and job/event reliability principles. Exact API schemas, storage adapter, queue/worker technology, quantitative reliability targets, fault-injection and recovery evidence remain open. GAP-033–036 remain PARTIAL / OPEN; this approval does not authorize new distributed infrastructure or changes to current MVP persistence/API behavior.