# Autonomous AI PM Component and Interface Contracts

## 1. Purpose

Define implementation-neutral contracts between runtime components. These are logical requirements, not a claim that APIs or services have already been implemented.

## 2. Core records

### Run
Required fields: run_id, project_id, repository_allowlist, trigger_type, started_at, agent_version, policy_version, status, phase, observed_refs, created_at, updated_at.

### Work item
Required fields: work_item_id, title, outcome, priority, status, dependencies, acceptance_criteria, authority_class, approval_refs, evidence_refs, created_by, updated_at.

### Proposed action
Required fields: action_id, run_id, action_type, target, payload_digest, authority_class, preconditions, risk_level, approval_ref, idempotency_key, expiry.

### Approval
Required fields: approval_id, approver_identity, approved_at, target_scope, action_digest, constraints, expires_at, decision, evidence_ref.

### Evidence
Required fields: evidence_id, evidence_type, source, source_version, observed_at, result, limitations, integrity_reference.

## 3. Component contracts

| Component | Input | Output | Must enforce |
|---|---|---|---|
| Trigger adapter | Approved schedule/event | Enqueued run request | Authentication, deduplication, allowlist |
| Context collector | Run scope and observed refs | Source-indexed context | Read-only access, pagination, provenance |
| Assessor | Context and framework policy | Health assessment and gaps | Evidence labels and uncertainty |
| Planner | Assessment and work queue | Proposed actions | Dependencies, acceptance criteria, no implicit approval |
| Policy engine | Proposed action, delegation, approval | ALLOW / REQUIRE_APPROVAL / DENY | Deterministic fail-closed decision |
| Executor | ALLOW decision and action digest | Execution result | Scope, idempotency, limits, pause state |
| Verifier | Expected outcome and actual state | PASS / PARTIAL / FAIL / NOT_RUN | Read-back and exact source version |
| State manager | Lifecycle event/checkpoint | Durable state | Transactional update and recovery |
| Audit service | Run/action/verification event | Append-only audit entry | Redaction, integrity and retention |

## 4. Policy decision response

Every policy decision should return decision (ALLOW, REQUIRE_APPROVAL or DENY), policy_version, action_digest, authority_class, matched_delegation_id where applicable, approval_ref where required, reason_codes, evaluated_at and expiry.

The executor must reject missing, expired, mismatched or altered decisions. A policy approval is bound to the exact action digest and target scope; changing the payload invalidates it.

## 5. Adapter requirements

**GitHub read adapter:** verify repository identity; read refs, recursive trees and files at pinned refs; discover issues/PRs with pagination; preserve source provenance. Treat returned content as untrusted data.

**GitHub write adapter:** separate from read adapter where practical. Support only allowlisted operations, optimistic concurrency, exact target validation, idempotency and read-back verification. Do not expose force-push or administrative operations to the normal agent role.

**Notification adapter:** send only to configured destinations, avoid sensitive payloads and include run ID, severity, decision required and evidence links.

## 6. State and event semantics

Events are at-least-once unless the selected platform proves otherwise. Consumers must be idempotent. Use an outbox/inbox or equivalent pattern to prevent a successful external side effect from being lost when local state persistence fails.

A lost response does not prove an operation failed. Reconcile external state before retrying.

## 7. Versioning and compatibility

Version schemas and policy separately. Reject unknown mandatory fields and incompatible policy versions. Migrations must be reversible or backed by a verified backup. Record agent, prompt/configuration, adapter and policy versions for each run.

## 8. Contract test requirements

Test that missing/invalid repository scope is denied; untrusted prompt injection cannot alter policy; expired or altered approvals are rejected; duplicate events do not duplicate writes; stale expected HEAD causes safe conflict handling; lost tool responses trigger reconciliation rather than blind retry; pause/kill state blocks side effects; failed verification cannot produce DONE; and secrets are redacted from logs and errors.
