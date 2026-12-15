"""Core read-only collection, assessment, reporting and local persistence."""

from __future__ import annotations

import json
import re
import sqlite3
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


API_ROOT = "https://api.github.com"
REPO_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def load_config(path: Path) -> dict[str, Any]:
    config = json.loads(path.read_text(encoding="utf-8"))
    repository = config.get("repository", "")
    if not isinstance(repository, str) or not REPO_PATTERN.fullmatch(repository):
        raise ValueError("Config must contain one exact repository in OWNER/REPOSITORY form.")
    branch = config.get("branch", "main")
    if not isinstance(branch, str) or not branch.strip() or branch.startswith("-"):
        raise ValueError("Config branch is invalid.")
    files = config.get("project_files", [])
    if not isinstance(files, list) or any(
        not isinstance(item, str) or not item or item.startswith("/") or "\\" in item or "\x00" in item or ".." in Path(item).parts
        for item in files
    ):
        raise ValueError("project_files must be a list of safe repository-relative paths.")
    max_pages = int(config.get("max_pages", 3))
    per_page = int(config.get("per_page", 100))
    timeout = int(config.get("request_timeout_seconds", 20))
    stale_days = int(config.get("stale_after_days", 30))
    if not 1 <= max_pages <= 10 or not 1 <= per_page <= 100 or not 5 <= timeout <= 60 or not 1 <= stale_days <= 365:
        raise ValueError("Pagination, timeout or stale threshold is outside safe configured bounds.")
    repo_id = config.get("repository_id")
    if repo_id is not None and (not isinstance(repo_id, int) or repo_id <= 0):
        raise ValueError("repository_id must be a positive integer or null.")
    return {
        "repository": repository,
        "repository_id": repo_id,
        "branch": branch,
        "project_files": files,
        "max_pages": max_pages,
        "per_page": per_page,
        "request_timeout_seconds": timeout,
        "stale_after_days": stale_days,
    }


class GitHubReadOnlyClient:
    """Small GET-only GitHub API client. No mutation method is exposed."""

    def __init__(self, token: str, timeout: int = 20):
        if not token or "\n" in token or "\r" in token:
            raise ValueError("A valid GitHub token is required.")
        self._token = token
        self._timeout = timeout

    def get(self, path_or_url: str) -> Any:
        url = path_or_url if path_or_url.startswith("https://") else API_ROOT + path_or_url
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != "api.github.com":
            raise ValueError("Only HTTPS requests to api.github.com are permitted.")
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self._token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "read-only-ai-project-manager/0.1.0",
            },
            method="GET",
        )
        try:
            with urllib.request.urlopen(request, timeout=self._timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            # Do not include request headers or token in surfaced errors.
            raise RuntimeError(f"GitHub API returned HTTP {exc.code} for {parsed.path}.") from None
        except urllib.error.URLError as exc:
            raise RuntimeError(f"GitHub API connection failed: {exc.reason}") from None


def _pages(client: GitHubReadOnlyClient, endpoint: str, config: dict[str, Any]) -> tuple[list[dict[str, Any]], bool]:
    items: list[dict[str, Any]] = []
    truncated = False
    for page in range(1, config["max_pages"] + 1):
        query = urllib.parse.urlencode({"state": "open", "per_page": config["per_page"], "page": page})
        payload = client.get(f"{endpoint}?{query}")
        if not isinstance(payload, list):
            raise RuntimeError(f"Unexpected GitHub collection response for {endpoint}.")
        items.extend(item for item in payload if isinstance(item, dict))
        if len(payload) < config["per_page"]:
            break
        if page == config["max_pages"]:
            truncated = True
    return items, truncated


def collect(client: GitHubReadOnlyClient, config: dict[str, Any]) -> dict[str, Any]:
    """Collect one pinned snapshot from the exact configured repository."""
    repository = client.get(f"/repos/{config['repository']}")
    actual_name = str(repository.get("full_name", ""))
    if actual_name.casefold() != config["repository"].casefold():
        raise RuntimeError("Repository identity mismatch; refusing to continue.")
    if config["repository_id"] is not None and repository.get("id") != config["repository_id"]:
        raise RuntimeError("Repository numeric ID mismatch; refusing to continue.")

    branch = client.get(f"/repos/{config['repository']}/branches/{urllib.parse.quote(config['branch'], safe='')}")
    commit_sha = branch.get("commit", {}).get("sha")
    if not isinstance(commit_sha, str) or not re.fullmatch(r"[0-9a-f]{40}", commit_sha):
        raise RuntimeError("Could not establish a valid pinned branch commit SHA.")

    files: list[dict[str, Any]] = []
    limitations: list[str] = []
    for path in config["project_files"]:
        encoded_path = urllib.parse.quote(path, safe="/")
        try:
            item = client.get(
                f"/repos/{config['repository']}/contents/{encoded_path}?{urllib.parse.urlencode({'ref': commit_sha})}"
            )
            if item.get("type") != "file":
                limitations.append(f"Configured path is not a regular file: {path}")
                continue
            files.append({
                "path": path,
                "exists": True,
                "blob_sha": item.get("sha"),
                "size": item.get("size"),
                "html_url": item.get("html_url"),
                "pinned_commit": commit_sha,
            })
        except RuntimeError as exc:
            if "HTTP 404" in str(exc):
                files.append({"path": path, "exists": False, "pinned_commit": commit_sha})
            else:
                raise

    issues, issues_truncated = _pages(
        client, f"/repos/{config['repository']}/issues", config
    )
    # GitHub Issues endpoint includes PR-shaped objects; filter them out.
    issues = [item for item in issues if "pull_request" not in item]
    pulls, pulls_truncated = _pages(
        client, f"/repos/{config['repository']}/pulls", config
    )

    def compact(item: dict[str, Any], kind: str) -> dict[str, Any]:
        return {
            "kind": kind,
            "number": item.get("number"),
            "title": item.get("title"),
            "state": item.get("state"),
            "html_url": item.get("html_url"),
            "created_at": item.get("created_at"),
            "updated_at": item.get("updated_at"),
            "labels": [label.get("name") for label in item.get("labels", []) if isinstance(label, dict)],
            "draft": item.get("draft", False) if kind == "pull_request" else None,
        }

    if issues_truncated:
        limitations.append(f"Issue collection reached the configured {config['max_pages']}-page limit.")
    if pulls_truncated:
        limitations.append(f"Pull Request collection reached the configured {config['max_pages']}-page limit.")

    return {
        "run_id": str(uuid.uuid4()),
        "started_at": utc_now(),
        "repository": {
            "full_name": actual_name,
            "id": repository.get("id"),
            "private": repository.get("private"),
            "html_url": repository.get("html_url"),
        },
        "branch": config["branch"],
        "commit_sha": commit_sha,
        "commit_url": f"https://github.com/{config['repository']}/commit/{commit_sha}",
        "project_files": files,
        "issues": [compact(item, "issue") for item in issues],
        "pull_requests": [compact(item, "pull_request") for item in pulls],
        "limitations": limitations,
        "source": {
            "api": API_ROOT,
            "observed_at": utc_now(),
            "collection_mode": "read_only",
            "page_limit": config["max_pages"],
            "per_page": config["per_page"],
        },
    }


def assess(observed: dict[str, Any], config: dict[str, Any], now: datetime | None = None) -> dict[str, Any]:
    """Produce conservative, observable signals; never infer an overall project RAG."""
    now = now or datetime.now(timezone.utc)
    cutoff = now - timedelta(days=config["stale_after_days"])
    stale: list[dict[str, Any]] = []
    for item in observed["issues"] + observed["pull_requests"]:
        updated = parse_time(item.get("updated_at"))
        if updated and updated < cutoff:
            stale.append({
                "kind": item["kind"],
                "number": item["number"],
                "title": item["title"],
                "updated_at": item["updated_at"],
                "url": item["html_url"],
            })

    missing_files = [item["path"] for item in observed["project_files"] if not item["exists"]]
    signals = []
    if missing_files:
        signals.append({
            "severity": "attention",
            "code": "CONFIGURED_PROJECT_DOCUMENT_MISSING",
            "message": "One or more configured project documents were not found at the observed commit.",
            "evidence": missing_files,
        })
    if stale:
        signals.append({
            "severity": "review",
            "code": "OPEN_WORK_ITEMS_STALE",
            "message": f"{len(stale)} open work item(s) have no GitHub update within {config['stale_after_days']} days.",
            "evidence": stale,
        })
    if observed["limitations"]:
        signals.append({
            "severity": "limitation",
            "code": "COLLECTION_LIMITATION",
            "message": "The snapshot is incomplete or has collection limitations.",
            "evidence": observed["limitations"],
        })

    return {
        "overall_project_status": "NOT_ASSESSED",
        "interpretation": "Signals are observations for human review, not a project RAG rating or an approval.",
        "counts": {
            "open_issues": len(observed["issues"]),
            "open_pull_requests": len(observed["pull_requests"]),
            "configured_documents": len(observed["project_files"]),
            "missing_configured_documents": len(missing_files),
            "stale_open_work_items": len(stale),
        },
        "signals": signals,
        "proposed_next_actions": [
            {
                "priority": "P1",
                "action": f"Review missing configured document: {path}",
                "acceptance_criteria": "Owner confirms the expected path or updates the local allowlisted configuration; no repository change is made by this agent.",
                "evidence": observed["commit_url"],
            }
            for path in missing_files
        ] + [
            {
                "priority": "P2",
                "action": f"Review stale {item['kind']} #{item['number']}: {item['title']}",
                "acceptance_criteria": "A human confirms whether the item remains active, is blocked, or is complete.",
                "evidence": item["url"],
            }
            for item in stale
        ],
    }


def render_markdown(run: dict[str, Any]) -> str:
    observed = run["observed"]
    assessment = run["assessment"]
    lines = [
        "# Project Health Observation",
        "",
        f"- Run ID: `{run['run_id']}`",
        f"- Repository: [{observed['repository']['full_name']}]({observed['repository']['html_url']})",
        f"- Branch: `{observed['branch']}`",
        f"- Pinned commit: [{observed['commit_sha'][:12]}]({observed['commit_url']})",
        f"- Observed: {observed['source']['observed_at']}",
        f"- Run status: **{run['status']}**",
        "- Overall project status: **NOT ASSESSED**",
        "",
        "## Observable counts",
        "",
        f"- Open Issues: {assessment['counts']['open_issues']}",
        f"- Open Pull Requests: {assessment['counts']['open_pull_requests']}",
        f"- Configured documents: {assessment['counts']['configured_documents']}",
        f"- Missing configured documents: {assessment['counts']['missing_configured_documents']}",
        f"- Stale open work items: {assessment['counts']['stale_open_work_items']}",
        "",
        "## Signals",
        "",
    ]
    if not assessment["signals"]:
        lines.append("No configured observation signal was triggered. This is not proof that the project is healthy.")
    for signal in assessment["signals"]:
        lines.append(f"- **{signal['severity'].upper()} — {signal['code']}**: {signal['message']}")
    lines.extend(["", "## Proposed next actions", ""])
    if not assessment["proposed_next_actions"]:
        lines.append("No proposed follow-up from the configured checks.")
    for action in assessment["proposed_next_actions"]:
        lines.extend([
            f"- **{action['priority']}** {action['action']}",
            f"  - Acceptance: {action['acceptance_criteria']}",
            f"  - Evidence: {action['evidence']}",
        ])
    lines.extend(["", "## Limitations", ""])
    if observed["limitations"]:
        lines.extend(f"- {item}" for item in observed["limitations"])
    else:
        lines.append("- No collection limit was reached; this remains a bounded snapshot, not a full audit.")
    lines.extend([
        "",
        "## Authority boundary",
        "",
        "This report is advisory. No GitHub write operation, code execution, approval, deployment or project-status change was performed.",
        "",
    ])
    return "\n".join(lines)


class RunStore:
    """Local SQLite run history; not represented as immutable or tamper-proof."""

    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(path)
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS runs (
                run_id TEXT PRIMARY KEY,
                repository TEXT NOT NULL,
                commit_sha TEXT NOT NULL,
                status TEXT NOT NULL,
                completed_at TEXT NOT NULL,
                payload_json TEXT NOT NULL
            )
        """)
        self.connection.commit()

    def save(self, run: dict[str, Any]) -> None:
        self.connection.execute(
            "INSERT INTO runs(run_id, repository, commit_sha, status, completed_at, payload_json) VALUES (?, ?, ?, ?, ?, ?)",
            (
                run["run_id"],
                run["repository"],
                run["commit_sha"],
                run["status"],
                run["completed_at"],
                json.dumps(run, ensure_ascii=False),
            ),
        )
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()

    def __enter__(self) -> "RunStore":
        return self

    def __exit__(self, exc_type: Any, exc: Any, traceback: Any) -> None:
        self.close()
