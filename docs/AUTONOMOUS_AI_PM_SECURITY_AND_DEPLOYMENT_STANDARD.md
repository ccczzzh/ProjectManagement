# Autonomous AI PM Security and Deployment Standard

## 1. Purpose

Set minimum security and deployment controls for a persistent AI PM runtime. Apply the existing Security, Privacy and Compliance Management, AI/ML Governance Management, Data Governance Management and DevOps standards; this document adds runtime-specific controls.

## 2. Identity and credentials

- Use a dedicated machine identity for the execution runtime, separate from human Owner identities.
- Grant minimum GitHub permissions and repository scope needed for the current stage.
- Prefer read-only access for the initial pilot.
- Use short-lived credentials or managed app installation credentials where supported.
- Store credentials only in an approved secret manager; never in source files, prompts, logs or issue comments.
- Rotate and revoke credentials through a documented owner-controlled process.
- Do not use a human personal access token as an undocumented permanent service identity.

## 3. Network and execution isolation

- Separate the agent control plane from project execution environments.
- Deny arbitrary shell, network, database and production access by default.
- Allow outbound destinations explicitly; block metadata endpoints and unnecessary internal network routes.
- Run workers with non-root identity, restricted filesystem access, resource quotas and process isolation.
- Treat repository content and tool outputs as untrusted; validate inputs and constrain output destinations.
- Do not execute code from an issue, PR, repository file or model response without a separately approved execution policy.

## 4. Model and prompt security

- Keep trusted system/developer policy separate from retrieved project content.
- Apply instruction hierarchy and content isolation to prevent prompt injection from GitHub content.
- Give the model only task-relevant context and minimise personal/confidential data.
- Validate model-generated actions through deterministic policy code and strict schemas.
- The model cannot alter policy, approve its own action, retrieve secrets or widen tool permissions.
- Record model/provider, model version where available, policy version and relevant configuration identifiers.

## 5. Data protection

Classify project data before connecting sources. Define purpose, lawful basis where applicable, retention, residency, access and deletion controls with the relevant owner. Avoid copying entire repositories or conversations when targeted retrieval is sufficient. Redact personal data and secrets from logs and notifications. Do not use sensitive data for model training unless separately authorised and contractually permitted.

## 6. Deployment environments

Use separate development, test and production runtime environments. The initial read-only pilot should use a non-production runtime and a single allowlisted repository. Promote configuration through controlled change, not ad hoc edits in a live worker.

No production project environment access is required for the first pilot.

## 7. Operational security controls

Required controls include central secret management and rotation; least-privilege identities and repository allowlists; encryption in transit and at rest; authenticated event endpoints and signature verification where available; rate limits, quotas and anomaly alerts; immutable or tamper-evident audit records; dependency and image vulnerability management; backups and tested restoration; incident response, credential revocation and emergency pause; periodic access and policy reviews.

## 8. Deployment gates

### D0 — Design review
Threat model, data flow, identity model, permissions, cost model and operational ownership reviewed.

### D1 — Read-only sandbox
Single repository, read-only identity, no external side effects, synthetic or approved low-sensitivity test data.

### D2 — Supervised pilot
Human reviews each proposed action. Any write is performed manually or through a narrowly approved test scope.

### D3 — Bounded autonomous writes
Only after separate written delegation, verified branch protections, tested rollback/recovery, idempotency and monitoring. Restrict paths and operations.

### D4 — Expanded operation
Requires evidence from the bounded pilot, updated risk assessment, operational support model and explicit Owner approval.

Passing a design gate is not proof of deployment or production readiness.

## 9. Incident and shutdown

On suspected compromise, prompt injection with side effects, secret leakage, unexpected write, data exposure or policy bypass: pause runs, revoke affected credentials, preserve logs, notify the designated security owner and follow incident response. Resume only after authorised review and documented containment.

## 10. Deployment evidence

For each environment retain architecture/configuration version, identity and permission evidence, secret-management evidence without secret values, network rules, test results, run logs, monitoring alerts, backup/restore evidence, approval and residual risk acceptance.
