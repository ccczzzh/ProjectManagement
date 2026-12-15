# Read-only AI Project Manager Agent MVP

A small, dependency-free Python MVP for observing one explicitly allowlisted GitHub repository, producing an evidence-labelled project health report, and persisting run history locally.

**This is an observer, not an autonomous writer.** The implementation contains no GitHub mutation methods. It does not create issues, comment on PRs, change files, create branches, merge, deploy, execute repository code, or schedule itself.

## Requirements

- Python 3.11+
- A GitHub token with read-only access to the selected repository (fine-grained token or GitHub App installation token).
- Network access to `api.github.com`.

Never put a token in the configuration file. Set it in the process environment as `GITHUB_TOKEN`.

## Configure

1. Copy `config.example.json` to a private local file, e.g. `config.json`.
2. Set `repository` to the exact owner/name selected by the Owner.
3. Set `branch` and the specific project documents to inspect.
4. Keep the configuration file and generated reports out of Git if they contain internal project data.

Example:

```bash
python -m pip install -e agent
export GITHUB_TOKEN="YOUR_READ_ONLY_TOKEN"
ai-pm-observe --config agent/config.json --output-dir agent/output --database agent/state/runs.sqlite3
```

Run from the repository root. Alternatively install the package in editable mode:

```bash
python -m pip install -e agent
python -m ai_pm_agent --config agent/config.json
```

The CLI prints the run ID and report paths. Reports are written as Markdown and JSON; the SQLite database stores run metadata and the report payload. The output directory and database are local runtime data, not committed project artefacts.

## What it reads

- Repository identity and selected branch head.
- The configured allowlisted files, pinned to the observed commit SHA.
- Open Issues and open Pull Requests, using bounded pagination.
- Source URLs, observed commit SHA, timestamps and collection limitations.

The collector does not download the full repository, inspect workflow secrets, read Actions logs, or execute repository content.

## Assessment semantics

The initial assessor reports observable signals only: open issue/PR counts, items with no GitHub update for the configured threshold, and missing configured project documents. It does not infer delivery health, risk acceptance, schedule confidence, budget status or completion from absence of data. All recommendations are proposals for a human to assess.

## Safety and operating limits

- Exact repository allowlist check on every run; optional numeric repository ID pin.
- Token supplied only via environment variable.
- HTTPS GitHub API requests; GET-only request method is hard-coded.
- Bounded page count and timeout.
- No shell/tool execution from repository content.
- No GitHub write adapter or write permission.
- A run is pinned to one observed branch commit; file reads use that SHA.
- SQLite run records are local and are not an immutable audit service.
- No scheduler, background worker, hosted runtime, alerts or credential provisioning is included.

## Tests

```bash
python -m pip install -e agent
python -m unittest discover -s agent/tests -v
ai-pm-observe --help
```

Tests are offline and use synthetic data. They do not validate live GitHub permissions or a deployed runtime. See [Validation and Pilot Runbook](VALIDATION_AND_PILOT_RUNBOOK.md) for staged acceptance.

## Current readiness

**Implementation status: local read-only MVP code delivered.** Live connection, credentials, Owner-selected pilot repository, runtime hosting, scheduled triggers, operational monitoring and pilot acceptance tests remain NOT CONFIGURED / NOT EXECUTED. Do not describe the agent as continuously running until those items are separately implemented and evidenced.
