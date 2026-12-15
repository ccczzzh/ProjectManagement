"""Offline tests for deterministic assessment and safety boundaries."""

import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from ai_pm_agent.core import GitHubReadOnlyClient, RunStore, assess, load_config, render_markdown


class CoreTests(unittest.TestCase):
    def test_config_requires_exact_owner_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"repository": "not-a-repo"}), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_config(path)

    def test_config_rejects_parent_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({
                "repository": "owner/repo",
                "project_files": ["../secret.txt"]
            }), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_config(path)

    def test_client_rejects_non_github_host(self):
        client = GitHubReadOnlyClient("dummy-token")
        with self.assertRaises(ValueError):
            client.get("https://example.com/anything")

    def test_assessment_does_not_invent_overall_rag(self):
        observed = {
            "issues": [],
            "pull_requests": [],
            "project_files": [{"path": "README.md", "exists": True}],
            "limitations": [],
            "commit_url": "https://github.com/owner/repo/commit/" + "a" * 40,
        }
        config = {"stale_after_days": 30}
        result = assess(observed, config, now=datetime(2026, 1, 1, tzinfo=timezone.utc))
        self.assertEqual(result["overall_project_status"], "NOT_ASSESSED")
        self.assertEqual(result["counts"]["open_issues"], 0)
        self.assertEqual(result["signals"], [])

    def test_assessment_flags_missing_docs_and_stale_items(self):
        observed = {
            "issues": [{
                "kind": "issue", "number": 7, "title": "Old task",
                "updated_at": "2025-10-01T00:00:00Z",
                "html_url": "https://github.com/owner/repo/issues/7"
            }],
            "pull_requests": [],
            "project_files": [{"path": "docs/plan.md", "exists": False}],
            "limitations": ["Issue collection reached page limit."],
            "commit_url": "https://github.com/owner/repo/commit/" + "b" * 40,
        }
        config = {"stale_after_days": 30}
        result = assess(observed, config, now=datetime(2026, 1, 1, tzinfo=timezone.utc))
        codes = {signal["code"] for signal in result["signals"]}
        self.assertEqual(codes, {
            "CONFIGURED_PROJECT_DOCUMENT_MISSING",
            "OPEN_WORK_ITEMS_STALE",
            "COLLECTION_LIMITATION",
        })
        self.assertEqual(len(result["proposed_next_actions"]), 2)

    def test_markdown_states_authority_boundary(self):
        run = {
            "run_id": "run-1",
            "status": "COMPLETED",
            "observed": {
                "repository": {"full_name": "owner/repo", "html_url": "https://github.com/owner/repo"},
                "branch": "main",
                "commit_sha": "c" * 40,
                "commit_url": "https://github.com/owner/repo/commit/" + "c" * 40,
                "source": {"observed_at": "2026-01-01T00:00:00Z"},
                "limitations": [],
            },
            "assessment": {
                "counts": {
                    "open_issues": 0, "open_pull_requests": 0, "configured_documents": 1,
                    "missing_configured_documents": 0, "stale_open_work_items": 0
                },
                "signals": [],
                "proposed_next_actions": [],
            },
        }
        report = render_markdown(run)
        self.assertIn("NOT ASSESSED", report)
        self.assertIn("No GitHub write operation", report)

    def test_run_store_persists_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state" / "runs.sqlite3"
            run = {
                "run_id": "run-1", "repository": "owner/repo", "commit_sha": "d" * 40,
                "status": "COMPLETED", "completed_at": "2026-01-01T00:00:00Z"
            }
            with RunStore(path) as store:
                store.save(run)
            import sqlite3
            with sqlite3.connect(path) as db:
                row = db.execute("SELECT repository, status FROM runs WHERE run_id = ?", ("run-1",)).fetchone()
            self.assertEqual(row, ("owner/repo", "COMPLETED"))


if __name__ == "__main__":
    unittest.main()
