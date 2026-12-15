# Project Gate and Approval Policy

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Governance standard  
**Status:** Baseline  
**Applies to:** Software, IT, AI/ML, data, and digital transformation projects

## 1. Purpose

This policy defines proportionate lifecycle gates, approval outcomes, minimum decision evidence, and authority requirements. It works with the Master Project Management Framework, Project Initiation Governance, Project Integration Management, and Project Authority and RACI.

A gate is a decision point, not a document-production exercise. Evidence must be sufficient for the decision and proportionate to materiality, uncertainty, and risk. Passing a gate authorises only the next stated stage and does not automatically approve expenditure, production access, deployment, or activities governed by separate controls.

## 2. Mandatory principles

- **Decision before progression:** Work beyond a gate's authority must not begin before the required decision is recorded.
- **Proportionate evidence:** Use existing valid evidence; do not rerun tests or recreate artefacts without a defined gap, change, expiry, or assurance need.
- **Explicit scope:** Each approval states what is approved, for which baseline/version, environment, duration, and constraints.
- **No implied approval:** Silence, attendance, elapsed time, or a green dashboard is not approval.
- **Independent assurance:** Apply independent checking where required by risk, policy, or separation-of-duties controls.
- **Control-owner authority:** Mandatory security, privacy, legal, safety, regulatory, finance, and operational approvals remain with their designated authorities.
- **Stop when unsafe or unjustified:** A project may be paused, restricted, redirected, or terminated where conditions are not met.

## 3. Lifecycle gates

Projects may combine or tailor gates only where the decision intent, authority, evidence, and control obligations remain explicit.

### G0 — Intake and classification

**Decision:** Accept for triage, reject, defer, or request clarification.

Minimum evidence:
- problem/opportunity and requesting business owner;
- intended outcome and expected value;
- initial scope boundary and affected stakeholders;
- urgency, constraints, known dependencies, and initial risk flags;
- proposed accountable owner.

Approval: Intake authority defined by the organisation. G0 does not authorise delivery or commitment of material project funds.

### G1 — Initiation and mandate

**Decision:** Approve bounded discovery, approve initiation, hold, redirect, or reject.

Minimum evidence:
- accountable Project Owner and Sponsor;
- business rationale, objectives, measurable outcomes, and success criteria;
- high-level scope, exclusions, assumptions, constraints, and options;
- feasibility and proportional delivery approach;
- initial cost, schedule, resource, risk, security, privacy, data, and compliance view;
- proposed governance, decision authorities, and acceptance ownership;
- explicit limits for any discovery or proof-of-concept authorisation.

Approval: Project Owner and any investment or enterprise authority required by policy. Discovery authorisation must state limits, duration, permitted data, environment, access, and prohibited actions.

### G2 — Planning and readiness to execute

**Decision:** Authorise execution against an approved integrated baseline, conditionally authorise defined work, or hold.

Minimum evidence:
- approved scope, schedule, cost, resource and quality baselines at an appropriate level;
- integrated plan, dependencies, milestones, assumptions, and critical path where relevant;
- delivery method, work packages, acceptance criteria, and Definition of Done;
- risk, issue, dependency, change, stakeholder, and communication arrangements;
- architecture and technical approach proportionate to complexity;
- security, privacy, data, legal, regulatory, and operational control plans where applicable;
- named roles, RACI, delegated limits, independent checking arrangements;
- evidence strategy, repository, configuration/version identification, and reporting cadence.

Approval: Project Owner or delegated governance authority; specialist approvals are obtained where required. Approval is limited to the stated baseline and authorised resources.

### G3 — Solution / design / build readiness (where applicable)

**Decision:** Approve design or implementation baseline for the next bounded delivery increment, request rework, or hold.

Minimum evidence as applicable:
- requirements traceability and acceptance criteria;
- architecture and material technical decisions;
- interface, data-flow, migration, resilience, and operational design;
- security threat/risk assessment and privacy assessment;
- AI/ML model, data, evaluation, human oversight, and misuse considerations where applicable;
- unresolved design findings, exceptions, and accepted residual risks;
- test strategy and environment/data controls.

Approval: Design/architecture authority and relevant control owners within their remit. This gate does not itself authorise production release.

### G4 — Verification and release readiness

**Decision:** Accept verified deliverable(s), authorise a specified release, conditionally authorise with explicit restrictions, or hold/reject.

Minimum evidence:
- versioned release candidate and traceability to approved scope;
- results of relevant tests and independent checks;
- defect and non-conformance status with disposition and residual risk;
- security, privacy, compliance, performance, resilience, accessibility, and data validation evidence as applicable;
- deployment, rollback, backup/recovery, monitoring, support, and incident arrangements;
- operational readiness, service ownership, user/customer communications, and training where relevant;
- formal business acceptance and required control-owner approvals;
- release window, environment, change record, and rollback criteria.

Approval: Named Release Authority and required business, service, security, privacy, and operational authorities. Conditional release must identify non-negotiable controls and explicit expiry/exit criteria. A material unresolved safety, legal, security, or privacy blocker cannot be waived by a general project gate.

### G5 — Operational transition and benefits review

**Decision:** Accept transition, continue heightened support, remediate, or return to delivery.

Minimum evidence:
- receiving service/operations owner and acceptance;
- support model, service levels, runbooks, access ownership, monitoring, and escalation paths;
- asset, configuration, data, model, and supplier records as applicable;
- known errors, residual risks, warranties, and open actions with owners and due dates;
- early performance and adoption measures against expected outcomes;
- completion of agreed handover and knowledge transfer.

Approval: Receiving operational/service owner and Project Owner or delegate. Handover is not complete merely because a release has occurred.

### G6 — Closure

**Decision:** Close, close with explicitly accepted residual actions, or keep open.

Minimum evidence:
- deliverable acceptance and scope disposition;
- final cost, schedule, resource, and performance summary;
- benefits baseline/measurement owner and follow-up plan;
- outstanding risks, issues, defects, claims, and actions transferred to named owners;
- final operational, data, security, privacy, supplier, and records handover as applicable;
- lessons learned and reusable artefacts;
- closure recommendation from PM and acceptance by Project Owner or delegated governance authority.

Closure must not erase unresolved obligations. Any residual action requires an owner, due date, acceptance authority, and tracking destination.

## 4. Gate decision outcomes

Every formal gate decision must use one of these outcomes:

| Outcome | Meaning | Permitted next step |
|---|---|---|
| **APPROVED** | Required evidence and controls are satisfied for the stated scope | Proceed within the approval boundary |
| **APPROVED_WITH_CONDITIONS** | Progress is allowed only under explicit, bounded conditions | Proceed only after conditions are assigned, monitored, and met as specified |
| **HOLD** | Evidence or decision is insufficient; no further gated activity is authorised | Resolve stated gaps and return for decision |
| **REWORK_REQUIRED** | Deliverable or evidence does not meet defined criteria | Correct and resubmit; affected approval remains ungranted |
| **REJECTED** | Proposal or deliverable is not accepted | Stop the proposed path; consider a new proposal if appropriate |
| **CANCELLED / TERMINATED** | Work is formally stopped by authorised decision | Execute safe close-down and obligations transfer |

A status such as “in progress”, “reviewed”, “noted”, or “no objection received” is not a gate outcome.

## 5. Approval record

Record each material gate decision in a durable, access-controlled project record with:

1. project identifier and gate;
2. date, decision authority, attendees/consulted parties where relevant;
3. exact scope, baseline, version, release, environment, and period covered;
4. evidence reviewed and references to source artefacts;
5. outcome and rationale;
6. conditions, exceptions, owners, due dates, and verification method;
7. risks accepted, named risk owner, authority, and expiry/review trigger;
8. explicit activities authorised and activities not authorised;
9. next decision point and escalation route.

Meeting minutes or status reports may contain this record if all required fields are present and approval is unambiguous.

## 6. Conditions, exceptions, and risk acceptance

Conditions must be specific, testable, owned, time-bound where appropriate, and linked to a consequence if unmet. Distinguish:
- **pre-condition:** must be satisfied before progression;
- **post-condition:** may be completed after progression only where the approving authority explicitly permits it and risk is acceptable;
- **restriction:** defines prohibited scope, users, data, environment, access, or duration;
- **exception:** a formally authorised deviation from a non-mandatory internal standard.

No exception may waive applicable law, contractual obligations, mandatory regulatory requirements, or non-delegable control responsibilities. Risk acceptance must be made by the named risk owner with authority commensurate with the exposure, and recorded in the risk register. Acceptance is not a substitute for remediation where a mandatory control is absent.

## 7. Reuse and freshness of evidence

Evidence may be reused when its source, scope, version, environment, method, and validity remain applicable. Reuse must be explicit and traceable. Reverification is required when:
- the relevant source, code, configuration, data, model, environment, or dependency has materially changed;
- the evidence is expired, invalidated, incomplete, or contradicted;
- the original test did not cover the current acceptance criterion;
- a control owner or applicable policy requires renewed assurance.

Do not rerun an unchanged test solely to create a newer timestamp. Record why reused evidence remains valid and identify any limits.

## 8. Gate tailoring and proportionality

The PM proposes a gate plan at initiation. A low-risk, small project may combine G2/G3 or G5/G6 if the distinct decisions and approvals remain recorded. A project with production systems, sensitive data, AI-driven consequential decisions, safety impact, regulated activity, significant suppliers, or material customer impact requires more explicit control evidence and specialist involvement.

Tailoring must record:
- gates combined, omitted, or added and rationale;
- retained decision objectives and authorities;
- mandatory specialist approvals;
- evidence proportionate to risk;
- triggers that require a previously tailored gate to be reinstated.

## 9. Escalation and stop-work

Any team member may raise a material concern. The PM must route it promptly to the authority capable of deciding it. Work must be paused or isolated where continuing could cause material harm, breach law or policy, compromise data/security, or invalidate evidence. Emergency response and incident procedures take precedence over routine gate scheduling.

## 10. Related standards

- Master Project Management Framework
- Project Initiation Governance
- Project Integration Management
- Project Authority and RACI
- Project Document Control
- Scope, Schedule, Cost, Quality, Risk, and Resource Management standards
- Applicable security, privacy, architecture, data, AI, release, and operational policies
