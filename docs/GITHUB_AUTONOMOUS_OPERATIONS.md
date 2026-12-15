# GitHub Autonomous Operations

## 1. Purpose

Define safe GitHub interaction for the hybrid AI PM: repository discovery, artefacts, issues, PRs, branches, commits and verification. This standard does not grant permissions; apply the Decision Policy and repository configuration.

## 2. Initial inspection

Before each write cycle:
1. Confirm repository identity and allowlist.
2. Fetch current default branch and exact HEAD SHA.
3. Inspect recursive tree and target paths.
4. Read applicable standards and target files at the observed commit.
5. Check open PRs/issues and recent commits for concurrent work.
6. Confirm branch protection, required review and available permissions where accessible.
7. Record observation time and source identifiers.

Never use a stale cached tree as the basis for a write.

## 3. Write transaction

For an authorised update:
1. Prepare a minimal, scoped diff.
2. Check target paths for unintended overwrite.
3. Create blobs and a tree based on the observed tree.
4. Create one atomic commit with a meaningful message.
5. Update the authorised ref using an expected-head/lease check.
6. If the expected head differs, stop, fetch the new head, reconcile and re-review. Never blindly retry.
7. Read back the commit, tree and every changed file at the exact commit SHA.
8. Verify changed paths, blob IDs, content, links and acceptance criteria.
9. Record before/after commit, parent, tree, paths and verification result.

Use a feature branch and PR where repository policy or delegation requires it. Direct-to-main is permitted only when expressly delegated and compatible with branch protection. This framework never overrides GitHub repository controls.

## 4. Concurrency and idempotency

Use optimistic concurrency. Do not force updates to resolve a race. Before retrying a failed write, inspect the current branch and determine whether the intended change is already present. Use stable work IDs and content checks to avoid duplicate issues, commits or records.

## 5. Scope control

Limit writes to allowlisted repositories, branches and paths. Do not alter workflows, secrets, permissions, branch protections, billing, webhooks or repository administration without separate approval. Do not modify unrelated files for cosmetic consistency.

## 6. Evidence and audit

Retain cycle/run ID and agent identity/version; repository, branch and observed base SHA; authority/approval reference; reason and intended outcome; changed paths and blob/tree/commit SHAs; verification performed and results; errors, retries, conflicts and limitations; next action and handover state.

Never store access tokens, private keys, passwords or secrets in repository files, logs or prompts.

## 7. Failure handling

On permission errors, API failures, rate limits, conflicting updates or partial completion, stop dependent writes; preserve last verified state; record the failed operation and response category without secrets; retry only transient failures with bounded backoff and idempotency; escalate persistent or ambiguous failures. Never report an unverified write as complete.

## 8. Branch and merge controls

The agent may prepare PRs, review evidence and recommend merge readiness. Merge authority must be separately delegated and satisfy required independent review, checks and approval. The authoring agent must not self-approve where independent review is required.
