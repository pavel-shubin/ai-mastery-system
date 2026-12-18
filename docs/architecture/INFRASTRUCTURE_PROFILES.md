# AMS Architecture 1.0.0 — Infrastructure Profiles

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED PLANNING PROFILE MODEL — RESOURCE ENVELOPES UNMEASURED / UNAPPROVED  
**Gap:** GAP-039  
**Decision basis:** Approved local-first Mac deployment, Docker Compose, localhost-only exposure, cloud deferred, portability retained. The resource envelopes below are planning proposals, not approved host requirements or measured capacity guarantees.

## 1. Profile intent

| Profile | Intended environment | Workload | Approval status |
|---|---|---|---|
| Light | Personal Mac/local development | App + PostgreSQL; no always-on worker or separate vector/object service | PROPOSED |
| Standard | Higher-volume personal use or capable home server | App + PostgreSQL/pgvector + optional worker and local storage adapter | PROPOSED |
| Extended | Future home server or separately approved cloud | Independently deployable API, database, workers, storage, observability and backup services | PROPOSED; cloud deployment deferred |

## 2. Proposed resource envelopes

These are initial planning limits for container resources, not claims about measured application consumption. They must be validated against real workload and available host memory/disk before enforcement.

| Service | Light | Standard | Extended |
|---|---:|---:|---:|
| App/API | 1 vCPU; 768 MiB RAM | 2 vCPU; 1.5 GiB RAM | 4 vCPU; 4 GiB RAM per replica |
| PostgreSQL | 1 vCPU; 1 GiB RAM | 2 vCPU; 2 GiB RAM | 4 vCPU; 8 GiB RAM baseline, scale by measured workload |
| Worker/agent runtime | Disabled by default | Optional: 1 vCPU; 768 MiB RAM | Separate isolated pool; 4 vCPU; 4 GiB RAM per worker as an initial envelope |
| Observability | Docker logs + health checks | Local metrics/log retention service optional | Dedicated monitored service; sizing from retention/ingestion |
| Persistent disk planning | Reserve at least 10 GiB for DB/content plus growth | Reserve at least 50 GiB for DB/content/indexes plus growth | 100 GiB+ initial allocation, expand based on measured data/retention |
| Network | App bound to 127.0.0.1; DB internal only | Same by default; private LAN access requires separate security approval | Authenticated TLS perimeter; private service networks; no public registration |

Do not apply CPU/memory limits to the current Compose deployment until the host's actual memory and available disk have been checked and the profile approved. Docker Desktop memory allocation is separate from container limits.

## 3. Service topology

### Light — default local-first

- Host: user's Mac.
- Runtime: Docker Compose.
- App: FastAPI container; host mapping only to 127.0.0.1:8000.
- Database: PostgreSQL 16 on private Compose network; persistent named volume; no host port.
- Storage: current MVP database-backed metadata; object storage adapter deferred.
- Worker: off unless a specific approved asynchronous feature requires it.
- Secrets: local gitignored .env with placeholder-only .env.example.
- Observability: health endpoint and container logs.
- Backup: documented PostgreSQL dump and volume-aware recovery procedure; restore drill required before claiming backup readiness.

### Standard — expanded personal use

- App/API and worker may be separate services.
- PostgreSQL/pgvector remains private; vector extension and index sizing must be tested.
- Storage adapter is local/provider-neutral and accessed only through the storage contract.
- Worker has separate workload identity, filesystem/network restrictions and resource limits.
- Add local metrics and log retention with redaction.
- Keep app loopback-only unless an explicit security review approves private LAN access.

### Extended — future, not currently authorized for deployment

- Separate API, database, worker/agent execution, object storage, observability and backup services.
- Authenticated ingress with TLS; identity and RBAC enforced before any user data access.
- Private service-to-service network, workload identity, secret manager and audit pipeline.
- Database backup, object backup and recovery objectives defined and tested.
- Multi-user isolation and tenant boundaries verified before onboarding additional users.
- Cloud provider, region, topology, resource autoscaling and public exposure require a separate user-approved decision.

## 4. Network and persistence invariants

- Current app host binding remains 127.0.0.1:8000.
- PostgreSQL is not published to the host.
- PostgreSQL named volume is persistent; normal maintenance must not use docker compose down -v.
- Secrets remain outside Git and frontend assets.
- Public/LAN exposure is not enabled by a profile name; it requires explicit security approval.
- The Light profile is the only profile currently aligned to the delivered MVP topology.
- Cloud deployment remains deferred even though portability is an architecture requirement.

## 5. Operational readiness requirements

Each deployable profile must define:
- Supported host OS/runtime and dependency versions.
- CPU/RAM/disk baseline and alert thresholds.
- Service health checks and startup dependency rules.
- Persistent volumes and backup/restore procedure.
- Network exposure and identity requirements.
- Secret source, injection, rotation and revocation.
- Logs/metrics/traces, retention and redaction.
- Update strategy, rollback and schema migration procedure.
- Recovery tests and evidence.

## 6. Quantitative SLOs intentionally not invented

The architecture record does not currently contain approved latency, throughput, availability, recovery-time (RTO), recovery-point (RPO), retention, or maximum-dataset targets. Those values must be derived from workload expectations and explicitly approved; the resource envelopes above do not imply SLO compliance.

**Disposition:** A concrete, reviewable initial profile proposal now exists. GAP-039 remains OPEN until host resource availability is checked, profile values are approved, and backup/restore and operational checks are demonstrated.

## 7. User approval boundary — 2026-12-19

The user approved Light, Standard and Extended as planning profile categories only. The numeric CPU/RAM/disk envelopes in this document remain planning estimates, not approved host requirements or measured capacity guarantees. Validate against actual host/workload and backup/restore evidence before enforcing or declaring profiles operationally ready. GAP-039 remains PARTIAL / OPEN.