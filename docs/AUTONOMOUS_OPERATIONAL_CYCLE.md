# Autonomous Operational Cycle

## 1. Purpose

Define how the persistent execution agent starts, schedules, pauses, resumes and hands over work. This turns the workflow into a controlled runtime process.

## 2. Trigger model

Support configured triggers such as scheduled polling, GitHub events (issue/PR/commit changes), explicit Owner commands, dependent-task completion or approval deadlines. Triggers initiate bounded cycles and do not expand authority. Debounce duplicate events and enforce concurrency limits so only one writer operates on a given project scope at a time.

## 3. Run lifecycle

QUEUED → STARTING → INSPECTING → ASSESSING → PLANNING → WAITING_FOR_APPROVAL or EXECUTING → VERIFYING → RECORDING → COMPLETED.

Alternative states: PAUSED, BLOCKED, FAILED, CANCELLED, RECOVERY_REQUIRED.

Each run has a unique run ID, trigger, start/end time, agent version, project/repository scope, observed HEAD, current phase, action IDs, approval references and outcome.

## 4. Durable run state

Persist a minimal checkpoint after each meaningful phase:
- last verified repository/branch/commit;
- current work item and phase;
- completed action IDs and idempotency keys;
- pending approvals and dependencies;
- changed files/records;
- verification evidence;
- retry count and next eligible retry;
- pause/kill status and handover notes.

Use an approved durable store with access control and retention. Do not store secrets or unnecessary personal data. GitHub may hold the human-readable audit record while runtime storage holds execution checkpoints; reconcile them by run ID.

## 5. Scheduling and limits

The Owner or administrator configures maximum cycle duration, concurrent runs, API rate, retries, compute/token budget, allowed working hours if applicable, and maximum changes per cycle. At a limit, stop safely, persist state and schedule/request continuation. Do not evade limits by spawning extra agents or identities.

## 6. Pause, resume and recovery

Before every write or external side effect, check pause/kill state and delegation validity. On restart:
1. load last checkpoint;
2. re-read current GitHub state;
3. reconcile actual state against recorded actions;
4. detect partial or duplicate work;
5. resume only from a verified safe point.

If state cannot be reconciled, enter RECOVERY_REQUIRED and request human intervention. Never assume a prior tool call failed merely because its response was lost.

## 7. Notifications and handover

Notify the designated channel for reserved decisions, material risks, blocked work, failed verification, security incidents, repeated failures and completed milestones. Routine no-change cycles may be silent only if a durable health record is updated and the Owner approved that notification policy.

A handover states current status, last verified SHA, completed work, pending actions, blockers, approvals needed, next trigger and evidence links.

## 8. Monitoring

Monitor agent heartbeat, last successful cycle, queue age, repeated failures, permission changes, credential expiry, API limits and state-store health. If runtime is unavailable, do not imply monitoring continued. On recovery, reconcile before resuming writes.

## 9. Operational readiness

Before enabling autonomous execution, verify:
- runtime deployed and operator identified;
- least-privilege GitHub connection scoped to repositories/paths;
- standing delegation and reserved decisions documented;
- branch protection and independent review rules compatible;
- durable state, logs, retention and secret management operational;
- pause/kill switch tested;
- cycle, spend, retry and concurrency limits configured;
- notifications and escalation contacts configured;
- read-only dry run and bounded write test reviewed.

Until all readiness conditions are met, operate in Observe/Plan mode only.
