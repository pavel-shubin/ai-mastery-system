# AMS Stage 01 — Package B/C Detailed Architecture Specifications

**Version:** 0.1.0  
**Status:** USER-APPROVED PRINCIPLES; DETAILED CONTRACT BASELINE FOR AUDIT REVIEW  
**Date:** 2026-12-19  
**Scope:** GAP-033–039; AC-03–AC-12  
**Decision boundary:** This elaborates the approved A–E package. It does not select a queue, storage vendor, secret-manager product, sandbox technology, production topology, numeric SLO, or measured resource guarantee.

## 1. Contract governance and evidence classes

Each control is classified as an architecture requirement, implementation evidence, or current-MVP boundary. No proposal is evidence that a future service is implemented. Existing API routes and SQL schema remain compatible until a separately reviewed migration is approved.

## 2. GAP-033 — API contract standard

### 2.1 Canonical contract envelope

All external application APIs use HTTPS in non-loopback deployment and the versioned `/api/v1` namespace. Local MVP loopback HTTP remains limited to the approved development topology.

Success behavior:
- Resource reads return a documented resource representation or collection envelope.
- Collections use `items`, `next_cursor` (nullable), and `limit`; cursor pagination is preferred for mutable/high-volume collections.
- Mutations return the resource and stable identifier. Asynchronous acceptance returns HTTP 202 with `job_id`, `status_url`, and `accepted_at`.
- Successful deletion may return HTTP 204.

Canonical error shape:
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Request validation failed.",
    "request_id": "opaque-correlation-id",
    "field_errors": [{"field": "name", "code": "required"}]
  }
}
```
This is a normative shape, not an implementation artifact. Never include stack traces, SQL, provider payloads, credentials, tokens, or sensitive values in client errors.

HTTP semantics: 400 malformed request; 401 missing/invalid authentication; 403 unauthorized action; 404 absent or intentionally concealed resource; 409 state/concurrency/idempotency conflict; 413 size limit; 422 semantic validation; 429 quota/rate limit; 500 unexpected internal failure; 502/503/504 bounded dependency failures. Error codes are stable identifiers; message text is not a compatibility key. Include request/correlation ID in responses and structured logs.

### 2.2 Validation, concurrency and idempotency

- Pydantic validates request/response boundaries; OpenAPI is generated from server contracts and checked in CI.
- Reject unknown fields on security-sensitive write models unless a versioned compatibility rule permits them.
- Set explicit body, upload, pagination, execution-time and output-size bounds per operation.
- Use optimistic concurrency (ETag/If-Match or explicit version token) where lost updates are possible.
- Idempotency keys are mandatory for operations that enqueue jobs, create external side effects, submit paid/provider work, or can be retried by clients. Scope a key to actor + operation + resource; persist result and expiry. Same key/same payload returns original result; same key/different payload returns 409.
- Do not promise exactly-once execution for external providers.

### 2.3 Authentication and authorization

- All non-loopback access is authenticated; authorization is server-side and default-deny.
- Permission scope is bound to module/resource/action. Resource ownership and tenant checks occur after authentication and before data access.
- Workload identities are distinct from human identities and carry audience, subject, scopes, expiry and revocation state.
- Privileged administrative actions require separate permission and an audit event.

### 2.4 Versioning and compatibility

- `/api/v1` is the major API compatibility boundary. Additive optional fields and endpoints are minor-compatible only if existing clients tolerate them.
- Removing/renaming fields, changing meaning, tightening accepted values, or changing side-effect semantics is breaking.
- Breaking changes require `/api/v2` or a documented migration with deprecation window, usage evidence, rollback and explicit approval.
- OpenAPI is versioned with the application release; CI checks schema validity, unique operation IDs, route ownership metadata and breaking diffs.
- Existing MVP routes remain supported; new canonical routes are additive aliases until migration is approved.

Every operation must specify contract ID, owner, method/path, request/response schema, permission, data classification, side-effect/idempotency classification, timeout/retry/cancel behavior, audit event, compatibility policy, and positive/negative/boundary/failure tests.

**Evidence:** MODULE_API_CONTRACTS.md maps all ten modules, dependencies, route surfaces and current MVP endpoints separately.  
**Implementation gate:** operation-level OpenAPI schemas and compatibility/security tests before enabling each endpoint.  
**Disposition:** GAP-033 architecture-defined; detailed operation schemas and runtime tests remain follow-up work.

## 3. GAP-034 — Data ownership, classification and migration

### 3.1 Ownership rules

- Exactly one authoritative writer per domain entity family.
- Cross-module writes occur only through the owning module contract or an explicitly governed platform command.
- Read models are derived/rebuildable and never become a second source of truth.
- Foreign keys enforce integrity but do not transfer write authority.
- Each entity family defines owner, consumers, classification, retention, deletion/export, backup/restore and audit requirements.

### 3.2 Classification baseline

| Class | Examples | Required handling |
|---|---|---|
| Public | Published course metadata, public documentation | Integrity/source attribution; no secrets |
| Internal | Draft prompts, non-public standards, operational configuration | Authenticated access; no public object URLs |
| Confidential | User progress, research notes, connector metadata, private artifacts | Owner/tenant checks, minimized logs, retention/export/delete |
| Secret | Passwords, API keys, OAuth refresh tokens, signing keys | Secret manager/injection only; never ordinary DB, Git, logs or client |

Classification is assigned by the owning module; the most restrictive class wins when data is combined. Logs inherit included data classification and redact confidential/secret payloads.

### 3.3 Physical MVP boundary and target migration

The seven physical MVP tables and constraints are recorded in DATA_OWNERSHIP_MATRIX.md. Current progress rows have no user_id/tenant_id: this is a single-user limitation.

Before multi-user access:
1. Introduce stable user and (if required) tenant identifiers through Identity & Access.
2. Add owner keys to every user-owned record and compound uniqueness constraints including owner scope.
3. Backfill existing records to the initial owner in a reversible migration.
4. Add owner-scoped query filters and database constraints where feasible.
5. Test cross-user read/write denial, export/delete, cascade behavior and rollback.
6. Do not enable multi-user routing until migration and authorization tests pass.

Academy exercise, assessment, skill, recommendation and Mentor tables are target entity families only; define detailed physical schema with the relevant Academy implementation slice.

**Evidence:** DATA_OWNERSHIP_MATRIX.md contains owner/consumer/lifecycle mappings and a source-verified physical MVP inventory.  
**Disposition:** GAP-034 architecture-defined for current ownership and target boundaries; target schema and multi-user migration are deferred implementation gates.

## 4. GAP-035 — Provider-neutral object storage protocol

Logical operations: put object with metadata/policy; get authorized stream; read metadata; delete subject to retention; create short-lived access grant. These are logical operations, not a selected wire protocol or SDK.

Required metadata: opaque object ID, owner module/entity, media type, byte length, SHA-256 (or stronger) checksum, creation timestamp, uploader/workload identity, classification, retention policy, version, provenance and lifecycle state.

- Object bytes are outside PostgreSQL; authoritative metadata/references are in PostgreSQL.
- Provider credentials are held only by the storage workload.
- No public bucket/container or permanent bearer URL by default.
- Access grants are short-lived, single-purpose and scoped to one object/action.
- Enforce maximum size, media allowlist, filename normalization, checksum verification and safe streaming.
- Scan uploads where file type/threat model warrants it; quarantined content is unavailable.
- Delete is denied during legal hold/retention lock unless authorized override exists; logical deletion and physical purge are distinct.
- Backup/restore preserves metadata-to-object integrity; reconciliation detects missing/orphaned objects.

Failure behavior:
- Retry transient network/service failures with bounded exponential backoff and jitter; do not retry authorization, validation, checksum mismatch or policy denial.
- Uploads use temporary/quarantine state and become visible only after integrity checks.
- Interrupted multipart uploads are expired by lifecycle policy.
- Database metadata and object writes are not assumed atomic: use pending → stored → verified → active states and reconciliation.
- Missing/corrupt objects produce stable not-found/integrity errors and audit events; never silently substitute another object.

**Implementation gate:** select local adapter/provider separately; verify authorization, size/type, checksum, interruption, lifecycle, backup/restore and orphan reconciliation.  
**Disposition:** GAP-035 architecture protocol defined; adapter and failure tests remain implementation evidence.

## 5. GAP-036 — Jobs and events reliability protocol

### 5.1 Job state machine

`accepted → queued → running → succeeded | failed | cancelled`; retryable failure transitions to `retry_wait → queued`; terminal failure after bounded attempts enters `dead_letter`. State changes are persisted and timestamped.

Each job contains opaque ID, schema/type version, owner module, actor/workload, input reference (never raw secret), idempotency key, correlation/causation IDs, attempt number, timestamps, deadline, cancellation request and safe error code.

### 5.2 Delivery and retry

- At-least-once delivery is the default assumption; exactly-once is not promised.
- Handler effects must be idempotent using persisted operation keys and transactional state.
- Retry only transient failures; exponential backoff with jitter and finite attempt/deadline budget.
- Validation, authorization, policy, unsupported-version and deterministic business failures are terminal.
- Dead-letter records preserve safe metadata and redacted error classification; replay requires authorized operator action and re-checks current policy.
- Cancellation is cooperative and cannot claim reversal of an already completed external side effect.
- Per-aggregate ordering is required only where domain semantics demand it; otherwise consumers tolerate reordering.
- Event consumers deduplicate by immutable event ID; incompatible major schema versions are rejected.

### 5.3 Atomic publication and recovery

- Use producer-owned transactional outbox where a domain mutation must atomically emit an event.
- Consumers persist inbox/deduplication record with state transition.
- Broker acknowledgement follows durable state persistence.
- Reconciliation identifies stuck leases, expired jobs, missing acknowledgements and orphaned outbox rows.
- Retention/replay windows are explicit per event class.
- Consequential external effects require applicable approval at dispatch time; material parameter changes invalidate approval.

**Implementation gate:** choose queue/broker only when a concrete workload requires it; test duplicate delivery, crash between side effect and ack, retry exhaustion, cancellation, ordering, replay and recovery.  
**Disposition:** GAP-036 architecture protocol defined; queue/worker and fault-injection remain later delivery evidence.

## 6. GAP-037 — Agent security and delegated authority

Every executable agent version declares stable ID/version, owner, purpose, workload identity, permitted tools/operations, resource/data scopes, network policy, sandbox profile, time/output/resource limits, approval class, retention and failure policy. Missing/invalid fields cause deny-by-default rejection.

Execution controls:
- Isolate agent execution from application/API and other runs.
- Restrict filesystem to per-run scratch plus explicit read-only mounts; no host home, Docker socket or arbitrary host path.
- Deny network by default; allow declared destinations/protocols through egress policy.
- Apply CPU, memory, process, wall-clock, output and storage quotas.
- Tool allowlists are operation/resource-specific, not merely connector-wide.
- Workload tokens are audience-bound, short-lived and revocable; never forward human session cookies.
- Treat prompts, retrieved documents, web pages and tool output as untrusted data. Model output cannot grant permissions or bypass host-side policy.
- Validate tool inputs/outputs against schemas.
- Consequential external actions require human approval bound to actor, action, exact parameters, destination, scope, expiry and policy version. Material changes invalidate approval.
- Authorized operators can cancel/kill runs; termination is recorded.
- Fail closed on identity/policy/sandbox/audit unavailability for privileged or externally visible actions.

Audit actor/workload, agent/version, tool/operation, resource, policy decision, approval reference, timestamp, correlation ID and safe result. Never log credentials or full sensitive payloads.

Required tests: unauthorized tool, scope escalation, cross-run filesystem access, blocked egress, prompt injection, expired/revoked identity, approval replay/parameter mutation, resource exhaustion, cancellation and audit integrity.

**Disposition:** GAP-037 architecture control/test specification defined; sandbox product and execution remain deferred and unavailable in MVP.

## 7. GAP-038 — Secrets lifecycle

Every secret has owner, purpose, consumer identity, environment, classification, source, expiry/rotation policy and revocation procedure.

Lifecycle:
1. Provision through approved local secret file or selected platform secret manager.
2. Deliver only to the service/workload at runtime; never bake into images or frontend assets.
3. Keep values out of command-line arguments, URLs, issue trackers, PCS and logs.
4. Redact known secret patterns and sensitive fields before logs/traces/errors; test with canary secrets.
5. Rotate by provision-new → validate → switch consumer → revoke-old; overlap only when supported and time-bounded.
6. Revoke immediately on suspected compromise; invalidate sessions/tokens and record non-secret audit event.
7. Backups exclude secret values unless separately approved encrypted custody/recovery design requires them; prefer controlled re-provisioning.
8. Audit access metadata, not secret values.

Local MVP rules: gitignored .env for development only; .env.example placeholders; only required variables passed to each container; app remains 127.0.0.1:8000; PostgreSQL private/no published host port; no LAN/public/cloud/multi-user exposure before identity/secret/authorization gates; preserve DB volume and never use docker compose down -v as routine troubleshooting.

**Disposition:** GAP-038 architecture lifecycle/test specification defined; secret-manager selection, managed delivery and rotation drills remain implementation/deployment gates.

## 8. GAP-039 — Infrastructure and operations profiles

- **Light:** current supported local MVP topology — FastAPI, PostgreSQL 16, private Compose network, app loopback port, persistent DB volume, .env, health endpoint and container logs.
- **Standard:** future personal/home-server profile — separate worker when justified; optional pgvector, provider-neutral object storage and local observability; private by default.
- **Extended:** future separately approved deployment — independently operated API, DB, worker/sandbox, object storage, observability and backup; authenticated TLS ingress, workload identity and tenant isolation before multi-user. Cloud requires separate approval.

Existing numeric CPU/RAM/disk figures in INFRASTRUCTURE_PROFILES.md are planning estimates only. Do not apply as container limits or host requirements without measurement. Record host baseline, Docker Desktop allocation, idle/peak CPU/RAM, DB growth, object/vector storage, job concurrency and recovery overhead. Set limits with documented headroom and load re-test.

Every deployable profile defines versioned configuration, liveness/readiness, structured redacted logs, bounded retention, request/DB/job/storage/resource/backup-age metrics, backup encryption/retention/integrity, controlled update/rollback/migration, incident paths and measured RTO/RPO only after workload/owner approval.

Backup/restore architecture baseline:
1. Quiesce or take consistent snapshot.
2. Create PostgreSQL backup appropriate to deployment; include required config metadata, exclude ordinary secret values.
3. Back up object bytes and metadata with matching version/checksum inventory.
4. Encrypt/restrict backup; off-host copy where appropriate.
5. Verify backup integrity.
6. Restore to isolated environment; validate schema, row counts/constraints, object checksums/references and app health.
7. Record measured restore duration/recovery point; update runbook and approved RTO/RPO.
8. Do not claim backup readiness until actual restore drill succeeds.

**Disposition:** GAP-039 architecture profile and operational control baseline defined; numeric capacity, SLO/RTO/RPO and restore evidence remain operational gates.

## 9. AC-03–AC-12 architecture evidence mapping

| AC | Architecture evidence | Remaining implementation/operational evidence | Architecture disposition |
|---|---|---|---|
| AC-03 | Ten-module API catalogue, dependency/owner matrix, single-writer data model | Cross-module contract enforcement tests | PASS WITH LIMITATIONS |
| AC-04 | API envelope, errors, validation, idempotency, versioning and compatibility | Per-operation OpenAPI generation and compatibility CI | PASS WITH LIMITATIONS |
| AC-05 | Domain owner, consumer, classification, lifecycle and physical MVP schema map | Target Academy schema and multi-user migration before that scope | PASS WITH LIMITATIONS |
| AC-06 | Storage logical API, metadata, authorization, lifecycle and failure state machine | Adapter and integrity/access/failure/recovery tests before storage feature release | PASS WITH LIMITATIONS |
| AC-07 | Job state machine, delivery/retry/dead-letter/idempotency/outbox/inbox/recovery | Queue/worker and fault-injection before async feature release | PASS WITH LIMITATIONS |
| AC-08 | Identity/RBAC/default-deny/tenant evolution and authorization contract | Identity service and positive/negative tests before non-loopback access | PASS WITH LIMITATIONS |
| AC-09 | Agent manifest, workload identity, sandbox boundaries, allowlist, approval and audit | Sandbox and adversarial tests before Agent Lab execution | PASS WITH LIMITATIONS |
| AC-10 | Secret inventory, custody, delivery, rotation, revocation, redaction and local policy | Managed delivery/rotation/redaction drills before production/external exposure | PASS WITH LIMITATIONS |
| AC-11 | Profile semantics, topology/network/persistence/portability invariants | Host resource measurements; Extended requires separate approval | PASS WITH LIMITATIONS |
| AC-12 | Operations/observability/update/backup-restore architecture and drill procedure | Execute restore drill, measure RTO/RPO and validate monitoring before operational readiness | PASS WITH LIMITATIONS |

These are architecture-gate results only. They do not pass operational or implementation release gates. AC-13 remains NOT MET until integrated audits pass, all GAPs have evidence-backed dispositions, PCS is reconciled, and the user separately accepts Stage 01.

## 10. Open implementation gates

- Operation-level OpenAPI schemas and compatibility tests (GAP-033).
- Full target Academy schema and reversible multi-user migration (GAP-034).
- Storage adapter and integrity/access/recovery tests (GAP-035).
- Queue/worker and fault-injection suite (GAP-036).
- Agent sandbox/workload identity implementation and adversarial tests (GAP-037).
- Secret manager/injection and rotation/revocation/redaction drills (GAP-038).
- Host measurements, profile limits, backup/restore drill and measured recovery objectives (GAP-039).
- Independent AUDIT-05/AUDIT-06 review; AC-13 and final Stage 01 acceptance are excluded from automatic completion.

## 11. Decision and safety invariants

This is a technical elaboration within the user's 2026-12-19 A–E approval. It does not approve a vendor/product or enable a future capability. Current MVP remains local-first, localhost-only and single-user. Stage 01 remains IN_PROGRESS / NOT COMPLETE; Stage 02 remains BLOCKED until all gates pass and separate explicit user acceptance is recorded.
