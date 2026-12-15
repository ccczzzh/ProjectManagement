# Batch 9 — Validation and Pilot Runbook

## Purpose

This runbook defines validation without silently enabling a persistent service or granting repository write access.

## Validation stages

| Stage | Procedure | Required evidence | Current status |
|---|---|---|---|
| V1 Static review | Inspect configuration validation, URL restrictions, GET-only API client, token handling and bounded pagination | Source commit and findings | REVIEWED; no formal static-analysis tool run |
| V2 Offline unit tests | Run tests on Python 3.11+ | Full output, interpreter version, exit code | NOT EXECUTED in current environment |
| V3 Packaging | Install editable package and invoke CLI help | Install log and help output | NOT EXECUTED |
| V4 Live read-only smoke test | Use Owner-approved repository and read-only token | Repository ID, commit SHA, report, zero writes | NOT AUTHORIZED / NOT EXECUTED |
| V5 Pilot acceptance | Review accuracy, traceability and missing-data handling | Completed acceptance record | NOT STARTED |
| V6 Persistent runtime | Select hosting, identity, secret store, trigger, monitoring and shutdown controls | Deployment approval and operational evidence | NOT STARTED |

## Offline validation

From the repository root:

```bash
python -m pip install -e agent
python -m unittest discover -s agent/tests -v
ai-pm-observe --help
```

Tests use synthetic data and require no GitHub token. They must not access GitHub.

## Live smoke test prerequisites

Do not start until the Owner explicitly selects the pilot repository and approves a dedicated read-only identity.

1. Use a fine-grained token or GitHub App installation identity restricted to the selected repository.
2. Grant only repository metadata, contents, issues and pull requests read permissions. Do not grant write, administration, Actions, secrets or deployment permissions.
3. Record the selected repository numeric ID in private local configuration.
4. Keep GITHUB_TOKEN, private config, SQLite state and reports outside version control.
5. Run one manual collection and verify repository name and numeric ID.
6. Confirm configured documents are pinned to the same observed branch commit SHA.
7. Inspect pagination limits and ensure incomplete snapshots are visibly marked.
8. Confirm report status remains NOT_ASSESSED and contains no inferred project RAG.
9. Confirm the agent performed zero GitHub writes.

## Stop conditions

Stop and report HOLD if repository identity or numeric ID differs, token scope cannot be verified, collection is incomplete without a visible limitation, output contains secrets, evidence is not traceable, or any write operation is attempted.

## Runtime preparation decision

This is a manually invoked local process. It has no scheduler, webhook receiver, hosted worker, notification channel, restart policy or on-call arrangement. These require a separate deployment decision after the read-only pilot passes.

## Evidence record template

- Pilot repository:
- Repository numeric ID:
- Approved identity / permission evidence:
- Agent source commit:
- Python version:
- Offline test command and exit code:
- Live run ID:
- Observed branch and commit SHA:
- Report locations:
- Pagination / collection limitations:
- Confirmed GitHub writes: 0
- Reviewer:
- Acceptance decision: PASS / CONDITIONAL PASS / HOLD / FAIL
- Outstanding actions:
