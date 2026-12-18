# AMS Architecture 1.0.0 — Security Control Matrix

**Artifact version:** 0.1.0  
**Status:** USER-APPROVED TARGET SECURITY PRINCIPLES — DETAILED POLICY / IMPLEMENTATION EVIDENCE OPEN  
**Gap:** GAP-037, GAP-038  
**Scope:** Target architecture controls and current MVP boundary; not a production-security certification.

## 1. Security baseline

The approved Security package establishes central identity, RBAC, workload identities, sandboxing, human approval gates, and audit. The approved local-first deployment remains bound to localhost; cloud and LAN/public exposure are deferred.

## 2. Control matrix

| ID | Control | Required behavior | Evidence required | Current MVP status |
|---|---|---|---|---|
| SEC-01 | Central identity | One authoritative identity/session service; no module invents independent user identities. | Identity design, session lifecycle and auth integration tests. | NOT IMPLEMENTED in current MVP; local-only single-user boundary. |
| SEC-02 | RBAC / least privilege | Deny by default; authorize every server-side resource/action. | Permission matrix and positive/negative API tests. | NOT IMPLEMENTED; do not expose beyond localhost. |
| SEC-03 | Workload identity | Agents, workers and connectors use distinct scoped identities, not a human's unrestricted session. | Workload identity issuance, scope, expiry and revocation tests. | NOT IMPLEMENTED; agent/workflow runtime not part of MVP. |
| SEC-04 | Tool allowlist | Every agent declares allowed tools, operations, resources and environment. | Agent manifest schema and denied-tool tests. | NOT IMPLEMENTED; Agent Lab is planned. |
| SEC-05 | Execution sandbox | Bound filesystem, process, network, CPU, memory, duration and output. | Sandbox policy plus escape/resource-exhaustion tests. | NOT IMPLEMENTED; no agent execution runtime in MVP. |
| SEC-06 | Human approval | Consequential or externally visible actions require explicit approval of exact action and parameters. | Approval state machine, actor/action/time record, replay and changed-parameter tests. | NOT IMPLEMENTED; no autonomous external action capability in MVP. |
| SEC-07 | Prompt injection boundary | Retrieved documents, web content, tool output and user data are untrusted inputs, not policy instructions. | Adversarial prompt-injection tests and policy enforcement traces. | NOT IMPLEMENTED; no RAG/agent execution in MVP. |
| SEC-08 | Connector isolation | Connector credentials and permissions are scoped per connector and workload. | Connector scope, revocation and cross-connector isolation tests. | NOT IMPLEMENTED; connector gateway is future work. |
| SEC-09 | Audit trail | Security decisions and consequential operations record actor/workload, action, resource, decision, approval, timestamp and correlation ID. | Append-only audit contract, access review, integrity and redaction tests. | PARTIAL: application logs/health only; no security audit service. |
| SEC-10 | Secret delivery | Secrets never enter Git, frontend bundles, URLs, ordinary logs or user-visible errors. | Secret scan, log-redaction and frontend bundle checks. | PARTIAL: .env ignored and .env.example uses placeholders; centralized delivery/rotation absent. |
| SEC-11 | Rotation and revocation | Credentials are rotated/revoked without broad shared-key reuse; stale credentials cease working. | Rotation/revocation drill and access audit. | NOT IMPLEMENTED as a managed service. |
| SEC-12 | Local network boundary | Application host port binds to 127.0.0.1; database has no host-published port. | Compose config and host port inspection. | IMPLEMENTED in Docker Compose; CI validates config. |
| SEC-13 | Secret redaction | Exceptions/logs/traces must not reveal credentials or sensitive payloads. | Automated redaction tests and log review. | NOT VERIFIED; no dedicated redaction suite. |
| SEC-14 | Data classification | Data classes determine access, retention, export, logging and storage policy. | Classification catalogue and per-entity mapping. | NOT IMPLEMENTED as a formal service. |
| SEC-15 | Human-controlled changes | Access changes, deletion, publishing, spending and production changes require an explicit authorization path. | Approval/authorization tests and audit evidence. | Not applicable to current limited MVP features; future actions require control before release. |

## 3. Threat scenarios and mitigations

| Threat | Required mitigation | Verification |
|---|---|---|
| Prompt injection in retrieved content | Treat retrieved text as untrusted; separate policy from data; tool policy enforced outside model context. | Adversarial retrieval tests. |
| Privilege escalation across modules | Owner-enforced API authorization; no cross-module direct writes; workload scopes. | Negative authorization tests. |
| Secret exfiltration through prompt/log/output | Secret isolation, redaction, scoped injection, output filtering. | Canary-secret tests in logs and outputs. |
| Unapproved external side effect | Human approval binds exact action, parameters, destination and time; changes invalidate approval. | Approval bypass/replay tests. |
| Sandbox escape/resource exhaustion | OS/container isolation, syscall/filesystem/network restrictions, quotas and timeouts. | Sandbox escape and resource exhaustion tests. |
| Confused deputy / credential reuse | Distinct workload identity and delegated scopes. | Cross-identity tests. |
| Audit tampering | Restricted append-only write path and integrity monitoring. | Tamper and access tests. |

## 4. Secrets lifecycle — minimum contract

1. Inventory secrets by owner, purpose, consumer, environment and classification.
2. Store secrets outside source control and outside browser-delivered assets.
3. Inject only the minimum secret to the service/workload that needs it.
4. Redact secrets before logging, tracing or returning errors.
5. Rotate with a documented overlap/cutover strategy.
6. Revoke compromised or retired credentials and record the event.
7. Keep ordinary database backups separate from secret recovery; re-provision through the controlled secret source.
8. Never request or place actual secret values in GitHub issues, PCS or chat.

## 5. Release boundary

The current MVP is a single-user local application and does not implement central authentication/RBAC, agent sandboxing, workload identities, connector isolation, or managed secrets. The localhost-only boundary is therefore a required safety control, not merely a convenience. Do not enable LAN, public, cloud, or multi-user exposure until the applicable controls are implemented and tested.

**Disposition:** Security principles are confirmed at architecture-package level. Implementation gaps are explicit. GAP-037 and GAP-038 remain OPEN pending detailed approval and test evidence.

## 6. User approval boundary — 2026-12-19

The user approved central identity, RBAC, workload identities, sandboxing, allowlisted tools, human approval gates, audit and the stated secret-handling principles as target architecture direction. This is not a production-security certification and does not mean these controls exist in the current MVP. Detailed policy, technologies, tests and implementation remain later-stage work. GAP-037–038 remain PARTIAL / OPEN.