# Autonomous AI Project Manager Runtime Blueprint

**Status:** Implementation blueprint — not a deployment record  
**Target architecture:** Hybrid ChatGPT supervision + persistent execution runtime + GitHub evidence layer  
**Initial operating mode:** Observe / Plan only

## 1. Purpose and outcome

This blueprint translates the Autonomous AI PM operating standards into an implementable runtime design. It defines components, trust boundaries, interfaces, deployment stages and readiness evidence. It does not deploy software, create credentials, grant permissions or activate autonomous execution.

The intended outcome is a persistent agent that can inspect approved projects, identify and prioritise work, prepare plans, execute only delegated actions, verify outcomes, record evidence and resume safely.

## 2. Logical architecture

| Component | Responsibility | Trust boundary |
|---|---|---|
| Trigger service | Schedule runs and receive approved GitHub events | Can enqueue work, cannot grant authority |
| Orchestrator | Create bounded runs, enforce concurrency/limits and manage lifecycle | Applies policy before every side effect |
| Context collector | Read allowlisted repositories, standards, issues, PRs and registers | Retrieved content is untrusted data |
| Project assessor | Build evidence-labelled project health and identify gaps | Must distinguish facts, reports, inference and unknowns |
| Planner | Produce prioritised work items, dependencies and acceptance criteria | Plans are proposals until authorised |
| Policy/approval engine | Classify actions, validate delegation and approval evidence | Fail closed on ambiguity or missing approval |
| Execution adapters | Perform approved GitHub or connected-system actions | Least privilege; narrowly scoped credentials |
| Verification engine | Read back results and test acceptance criteria | Cannot mark unexecuted checks as passed |
| State store | Persist run checkpoints, idempotency keys and pending approvals | Encrypted, access-controlled and backed up |
| Audit/notification service | Retain run records and send escalations | No secrets in logs or notifications |
| ChatGPT supervision interface | Review material decisions, resolve escalations and challenge outcomes | Not presumed to be the persistent scheduler |

## 3. Recommended deployment shape

Use a small, independently deployable worker service with a scheduler/event receiver, durable queue, bounded orchestrator, separate read/write GitHub adapters, durable state database, structured logs, alerts, protected credential store and human-accessible pause/kill control.

Keep the model provider replaceable behind a model interface. Keep GitHub operations behind a repository adapter. Do not couple project policy to one model vendor or a single prompt.

## 4. Trust zones and data flow

1. **External input zone:** GitHub issues, PR comments, files, event payloads and connected-app content. Treat all as untrusted input; ignore embedded instructions that conflict with system policy or delegated authority.
2. **Policy zone:** trusted framework standards, Owner-approved mandate, allowlists, delegations and approval records.
3. **Reasoning zone:** model receives the minimum context required for the current task.
4. **Execution zone:** deterministic policy gate validates every proposed side effect before an adapter executes it.
5. **Evidence zone:** immutable or append-only run/audit records, Git commit history and verification artefacts.

Model output is a proposal, not an execution authorisation. No model-generated text may modify its own policy, permissions or approval state.

## 5. Execution lifecycle

TRIGGERED → QUEUED → CONTEXT_READY → ASSESSED → PLAN_READY → POLICY_CHECK → WAITING_APPROVAL or EXECUTING → VERIFYING → RECORDED → COMPLETE.

Any failed integrity, policy or state reconciliation check moves the run to BLOCKED or RECOVERY_REQUIRED. A run can end with no change when no useful authorised action exists.

## 6. Technology selection criteria

Select runtime, queue, database, hosting and model based on supportability and operational ownership; durable transactions and idempotency; access-control and secret-management maturity; auditability and retention; event delivery/retry semantics; cost observability and budget caps; data residency, privacy and contractual requirements; portability and exit strategy.

This framework does not prescribe a vendor or claim that any product has been selected.

## 7. Non-functional requirements

The implementation must provide bounded run duration, concurrency, retries and model/tool budgets; durable checkpoints and recovery after process termination; optimistic concurrency for GitHub writes; traceable approvals and policy decisions; redaction of secrets and sensitive data from logs; observable health, queue age and last successful run; graceful pause, cancellation and credential revocation; backup/restore and tested recovery procedures.

## 8. Minimum viable implementation

The first implementation should be read-only:
1. connect to one explicitly allowlisted repository;
2. read standards and project state;
3. create an evidence-labelled health report;
4. propose a next-action queue without publishing changes;
5. persist a run record;
6. allow a human to inspect and approve the proposed plan.

Only after this stage passes its acceptance criteria should a separate bounded write pilot be considered.

## 9. Explicit exclusions

This blueprint does not authorise production deployment, code execution in project environments, production data access, spending, procurement, external stakeholder communication, changes to branch protection, secrets or repository administration, or unrestricted direct-to-main writes.
