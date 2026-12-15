# Autonomous AI PM Implementation Roadmap

## 1. Purpose

Define a gated path from the documentation framework to a functioning hybrid AI PM. This roadmap is a plan, not evidence that any stage has been deployed.

## 2. Delivery phases

| Phase | Outcome | Minimum exit evidence | Write authority |
|---|---|---|---|
| P0 — Architecture and ownership | Confirm runtime owner, model interface, data classification, repository scope and support model | Approved architecture, threat model, cost envelope, named operator | None |
| P1 — Read-only foundation | Agent inspects one allowlisted repository and persists run state | Read-only access test, provenance checks, durable checkpoint and recovery test | None |
| P2 — Assessment and planning | Evidence-labelled health assessment and next-action queue | Assessment quality review, duplicate-work check, human acceptance | None |
| P3 — Supervised action preparation | Agent prepares exact proposed changes and approval packages | Action digest, policy decision, approval UX and audit trail tests | No autonomous writes |
| P4 — Bounded write pilot | Agent performs narrowly delegated reversible writes in a test scope | Permission boundary tests, concurrency/idempotency, read-back, pause/rollback evidence | Explicit narrow delegation |
| P5 — Controlled project rollout | Expand to selected repositories and operation types | Pilot metrics, independent review, support and incident readiness, Owner approval | Per approved scope |
| P6 — Continuous operation | Scheduled/event-driven cycles with health monitoring and handover | Operational SLOs, recovery drills, cost controls, periodic access review | Standing delegation, still bounded |

Do not skip phases. A phase may be tailored or combined only with recorded rationale and equivalent evidence.

## 3. Initial pilot scope

Recommended initial pilot: one non-critical repository explicitly selected by the Owner; read-only GitHub access; one conservative scheduled trigger; no code execution, issue/PR writes or default-branch updates; one project health report and proposed next-action queue; human review of every report; durable state and structured audit logs.

The repository storing this framework is not automatically the pilot target. Its use requires explicit Owner selection and permission configuration.

## 4. Pilot success measures

Measure source coverage and provenance accuracy; factual accuracy and uncertainty labelling; material issue detection and false-positive rate; usefulness and priority quality of next-action recommendations; duplicate work avoided through evidence reuse; checkpoint/recovery success; policy-denial correctness; cost per completed assessment; and time to detect blocked or stale project state.

Define thresholds with the Owner before the pilot. Do not invent target values after seeing results.

## 5. Go/no-go decisions

Proceed only when all mandatory exit evidence exists and material risks are accepted by the authorised person. Missing permission, unverified state, critical security finding, unreliable provenance or uncontrolled cost is NO-GO for the affected phase.

## 6. Ownership and support

Before deployment identify business Owner and approval delegates; technical runtime operator; security/privacy contact; GitHub application/identity administrator; incident responder; model/provider service owner; budget owner and support hours.

The AI PM cannot assign these roles to itself.

## 7. First implementation backlog

1. Select runtime hosting model and technical operator.
2. Select one pilot repository and define data classification.
3. Approve a least-privilege GitHub read identity.
4. Implement durable run schema and scheduler/queue.
5. Implement read-only repository collector with provenance.
6. Implement evidence-labelled assessment and work queue.
7. Implement run audit, monitoring and pause control.
8. Execute read-only acceptance and recovery tests.
9. Review results and decide whether to enter supervised action preparation.

## 8. Current status

All phases are NOT_STARTED unless separate implementation evidence is recorded. This roadmap does not establish that a runtime exists, credentials are configured, triggers are active or an autonomous agent is operating.
