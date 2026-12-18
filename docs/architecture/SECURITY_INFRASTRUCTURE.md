# AMS Architecture 1.0.0 — Security, Secrets and Infrastructure

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED SECURITY / OPERATIONS PRINCIPLES — DETAILED DESIGN / VERIFICATION OPEN  
**Gaps:** GAP-037, GAP-038, GAP-039

This working proposal is derived from the approved Security and Operations packages, the local-first deployment decision, and the existing Docker Compose MVP. It is not a recovered historical specification or new approved decision.

## 1. Agent Security Specification — GAP-037

### 1.1 Trust boundaries

Treat these as separate trust domains:
1. Human user and browser.
2. AMS application/API.
3. AI provider/model gateway.
4. Agent and workflow execution runtime.
5. External tools/connectors.
6. Knowledge, database, and object storage.
7. Host OS and Docker infrastructure.

A component must not inherit authority merely because it is called by another trusted component. Each service/tool invocation must carry an authenticated identity and explicit authorization context.

### 1.2 Identity and authorization

- Central identity is the authority for user identity and session state.
- RBAC is the baseline authorization model; permissions should be scoped to module, resource, action, and environment where practical.
- Initial deployment supports one owner. Future multi-user expansion must preserve tenant/user isolation and must not assume all users are administrators.
- Workloads and agents use distinct workload identities rather than reusing a human session or broad application credential.
- Default deny applies when identity, scope, policy, or approval state is missing.
- Internet-accessible functions require authentication; no public self-registration is enabled.
- Authorization must be enforced server-side, not only in the UI.

### 1.3 Agent execution controls — PROPOSED

- Every agent has a declared purpose, owner, identity, allowed tools, data scopes, execution environment, and maximum action boundary.
- Tool permissions are allowlisted; no implicit access to all connectors, files, shell, or network.
- Execution occurs in a sandbox with filesystem, process, network, and resource limits appropriate to the task.
- Secrets are injected only for the specific execution and tool that requires them; agents must not read the global secret store.
- Prompt/tool inputs and retrieved content are treated as untrusted data; they cannot override system authorization or approval policies.
- Tool outputs are validated against schemas before downstream use.
- Agent runs have timeouts, cancellation, output limits, and safe failure states.
- High-impact or externally visible actions require explicit human approval before execution, including publishing, sending messages, changing access, deleting data, spending money, or modifying production resources.
- Approval records identify the human approver, action, exact parameters, scope, and time; material changes invalidate prior approval.
- Security-relevant actions and tool calls are audit logged with correlation IDs and redaction.

### 1.4 Audit requirements

Record actor/workload identity, action, resource, decision, policy result, approval reference, timestamp, correlation ID, and safe outcome metadata. Never record raw credentials, access tokens, or unnecessary sensitive payloads.

### 1.5 Threats requiring explicit tests

Prompt injection, cross-module privilege escalation, unauthorized tool use, data exfiltration, confused-deputy behavior, replay/duplicate actions, sandbox escape, secret leakage, unapproved external side effects, and audit-log tampering.

## 2. Secrets Delivery Specification — GAP-038

### 2.1 Secret classes

Human authentication secrets and session tokens; AI provider/API credentials; connector OAuth credentials and refresh tokens; database and service credentials; signing/encryption keys; and short-lived workload credentials.

Each secret requires an owner, purpose, consumer identity, scope, environment, rotation/revocation policy, and classification.

### 2.2 Delivery and storage rules — PROPOSED

- Never commit secrets to Git, issue bodies, documentation, browser bundles, test fixtures, or container images.
- Never place secret values in logs, traces, exception messages, URLs, or user-visible diagnostics.
- Browser clients receive only short-lived, narrowly scoped application sessions; provider credentials remain server-side.
- Local development may use a gitignored .env file with restrictive filesystem permissions; .env.example contains placeholders only.
- Docker services receive only the variables they require. Do not pass all secrets to every container.
- Production/future deployment should use a dedicated secret manager or platform-native secret injection; the provider is UNKNOWN / TO BE APPROVED.
- Prefer short-lived credentials and workload identity over long-lived shared keys.
- Rotation must support overlap or coordinated replacement where downtime would otherwise occur.
- Revocation must invalidate active access as promptly as the provider/platform permits.
- Secret values must be redacted in logs and excluded from backups unless the backup design explicitly protects and authorizes them.

### 2.3 Local Docker rules

- PostgreSQL credentials are local-only and must be changed from sample placeholders before use.
- .env remains untracked; .env.example must never contain a real credential.
- The app binds to 127.0.0.1:8000; PostgreSQL has no published host port in the approved MVP Compose profile.
- Do not delete the PostgreSQL volume as a troubleshooting shortcut.
- Do not expose the Docker daemon or database to LAN/public networks by default.

### 2.4 Required controls and tests

Secret scanning; repository history checks when a leak is suspected; log redaction tests; environment-variable allowlist review; rotation/revocation drill; least-privilege service configuration; and validation that secrets are absent from frontend assets and API responses.

## 3. Infrastructure Profiles — GAP-039

The approved initial environment is local-first on the user's Mac, using Docker Compose and localhost-only exposure. Portability to Linux/home server and a future approved cloud environment is retained. Cloud deployment is deferred.

### 3.1 Profile definitions — PROPOSED

| Profile | Intended use | Service composition | Exposure | Resource sizing |
|---|---|---|---|---|
| Light | Initial personal MVP / development | AMS app + PostgreSQL; optional local object-storage adapter only when required | App bound to loopback; DB internal Docker network only | Exact CPU/RAM/disk thresholds TBD; must fit supported Mac host. |
| Standard | Expanded personal use with more content and background work | App, PostgreSQL/pgvector, storage adapter, job worker, local observability | Private/local network; authenticated access; no public exposure by default | Quantitative profile TBD after workload measurement. |
| Extended | Future home-server or approved cloud deployment; possible multi-user evolution | Separately scalable app/API, database, storage, worker/agent runtime, observability, backup services | Authenticated perimeter, TLS, least-privilege service network; no public registration | Quantitative profile and topology require separate approval. |

The names Light/Standard/Extended are proposed profile labels; exact original profile names and resource thresholds were not preserved. They must not be represented as previously approved values.

### 3.2 Baseline topology

- Host: user's Mac for initial deployment.
- Runtime: Docker Compose.
- Application: FastAPI service, bound to 127.0.0.1:8000.
- Database: PostgreSQL 16 with persistent Docker volume and health check; no host-published DB port.
- Vector search: pgvector capability in PostgreSQL, subject to extension/version validation.
- Storage: provider-neutral adapter; exact implementation remains open.
- Worker/job service: optional until an approved asynchronous workload requires it.
- Network: private Compose network; only the app's loopback-bound port is exposed to the host.
- Configuration: local .env excluded from Git; sample values only in .env.example.
- Operations: logs/health checks, documented backup/restore, controlled image updates, and non-destructive maintenance.

### 3.3 Portability requirements

Keep module contracts independent from Docker-specific paths and local provider details. Document environment variables, health checks, persistent volumes, backup/restore, network boundaries, and startup dependencies. Future Linux/home-server/cloud profiles require separate threat, identity, backup, monitoring, and deployment reviews.

### 3.4 Operational safeguards

- Do not run docker compose down -v in normal maintenance or diagnosis; it removes persistent database data.
- Use non-destructive restart/rebuild procedures.
- Backups must be encrypted where they leave the host and restore-tested.
- Updates must be versioned, reviewable, and reversible through documented procedures.
- Monitor disk usage, database health, app health, job failures, and backup status.
- Keep production/public exposure out of scope until identity, TLS, secrets, backup/DR, and operational controls are accepted.

## 4. Required approval and verification

- Review threat model and agent permission matrix.
- Verify authentication and RBAC on every server-side operation.
- Test sandbox restrictions, tool allowlists, approval gates, and audit records.
- Verify secret redaction, rotation/revocation, and absence from Git/frontend/logs.
- Validate Compose network/port exposure and persistent data safety.
- Define and test resource thresholds and backup/restore before approving quantitative profiles.

## 5. Gap disposition

GAP-037–GAP-039 remain OPEN. This artifact is a derived proposal only. The user must approve the final agent security policy, secret delivery mechanism, exact infrastructure profiles, and any material change to deployment exposure.

## Detailed security and infrastructure artifacts

- [Security Control Matrix](SECURITY_CONTROL_MATRIX.md) maps target controls to evidence and explicitly identifies what the current MVP does not implement.
- [Infrastructure Profiles](INFRASTRUCTURE_PROFILES.md) proposes Light, Standard and Extended service/resource envelopes, network invariants and operations requirements. Resource figures are planning values only, not measured or approved host limits.


## 6. User approval boundary — 2026-12-19

The user approved the target security principles, secret lifecycle principles, local-first localhost-only network constraints, and Light/Standard/Extended as planning profiles only. Exact sandbox and production secret-manager technologies, resource envelopes, backup/restore objectives, operational runbooks and verification remain open. GAP-037–039 remain PARTIAL / OPEN.