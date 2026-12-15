"""CLI entry point for the read-only observer."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from .core import GitHubReadOnlyClient, RunStore, assess, collect, load_config, render_markdown, utc_now


def main() -> int:
    parser = argparse.ArgumentParser(description="Observe one allowlisted GitHub project (read-only).")
    parser.add_argument("--config", default="agent/config.json", help="Path to private JSON config.")
    parser.add_argument("--output-dir", default="agent/output", help="Local report output directory.")
    parser.add_argument("--database", default="agent/state/runs.sqlite3", help="Local SQLite run history.")
    args = parser.parse_args()

    try:
        config = load_config(Path(args.config))
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            raise RuntimeError("GITHUB_TOKEN is not set; provide a read-only token through the environment.")
        client = GitHubReadOnlyClient(token, config["request_timeout_seconds"])
        observed = collect(client, config)
        assessment = assess(observed, config)
        run = {
            "run_id": observed["run_id"],
            "started_at": observed["started_at"],
            "completed_at": utc_now(),
            "repository": observed["repository"]["full_name"],
            "repository_id": observed["repository"]["id"],
            "commit_sha": observed["commit_sha"],
            "status": "COMPLETED_WITH_LIMITATIONS" if observed["limitations"] else "COMPLETED",
            "observed": observed,
            "assessment": assessment,
        }

        output_dir = Path(args.output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        json_path = output_dir / f"{run['run_id']}.json"
        md_path = output_dir / f"{run['run_id']}.md"
        json_path.write_text(json.dumps(run, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        md_path.write_text(render_markdown(run), encoding="utf-8")

        with RunStore(Path(args.database)) as store:
            store.save(run)

        print(json.dumps({
            "run_id": run["run_id"],
            "status": run["status"],
            "commit_sha": run["commit_sha"],
            "json_report": str(json_path),
            "markdown_report": str(md_path),
            "database": args.database,
            "write_operations_performed": 0,
        }, indent=2))
        return 0
    except Exception as exc:  # CLI boundary: fail closed with concise error.
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
