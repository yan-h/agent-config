#!/usr/bin/env python3
"""Tests for review-pass: recursion guard, child environment, preamble and
repo-relative path stripping, using stub reviewer binaries."""

from __future__ import annotations

import os
import shlex
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("review-pass")


def make_exe(path: Path, body: str) -> None:
    path.write_text(body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)


def clean_env() -> dict[str, str]:
    # Strip inherited GIT_* repo-selection vars (exported to git hooks) and
    # REVIEW_PASS_ACTIVE so fixtures stay isolated from the caller's repo.
    return {
        k: v
        for k, v in os.environ.items()
        if not k.startswith("GIT_") and k != "REVIEW_PASS_ACTIVE"
    }


def init_repo(path: Path) -> tuple[str, str]:
    env = {
        **clean_env(),
        "GIT_AUTHOR_NAME": "Test",
        "GIT_AUTHOR_EMAIL": "test@example.com",
        "GIT_COMMITTER_NAME": "Test",
        "GIT_COMMITTER_EMAIL": "test@example.com",
    }
    git = lambda *args: subprocess.check_output(["git", "-C", str(path), *args], env=env, text=True).strip()
    path.mkdir()
    git("init", "-q")
    (path / "file.txt").write_text("base\n", encoding="utf-8")
    git("add", "file.txt")
    git("commit", "-q", "-m", "base")
    base = git("rev-parse", "HEAD")
    (path / "file.txt").write_text("head\n", encoding="utf-8")
    git("commit", "-q", "-am", "head")
    head = git("rev-parse", "HEAD")
    return base, head


class ReviewPassTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.repo = root / "repo"
        self.base, self.head = init_repo(self.repo)
        self.bin = root / "bin"
        self.bin.mkdir()
        self.brief = root / "brief.md"
        self.brief.write_text("Review brief body.\n", encoding="utf-8")
        self.out = root / "out.md"
        self.env = clean_env()
        self.env["PATH"] = f"{self.bin}:{self.env.get('PATH', '')}"

    def tearDown(self):
        self.tmp.cleanup()

    def run_pass(self, *args, env=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            env=self.env if env is None else env,
        )

    def test_refuses_nested_invocation_before_running_reviewer(self):
        marker = Path(self.tmp.name) / "ran"
        make_exe(self.bin / "codex", f"#!/bin/sh\necho ran > {shlex.quote(str(marker))}\n")
        nested_env = {**self.env, "REVIEW_PASS_ACTIVE": "1"}
        run = self.run_pass("codex", str(self.repo), self.head, self.base, str(self.out), env=nested_env)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("nested review-pass", run.stderr)
        self.assertFalse(marker.exists())

    def test_codex_exec_sets_active_env_adds_preamble_and_strips_clone_path(self):
        make_exe(
            self.bin / "codex",
            """#!/usr/bin/env python3
import os, sys
out = sys.argv[sys.argv.index("-o") + 1]
prompt = sys.stdin.read()
with open(out, "w", encoding="utf-8") as f:
    f.write(f"active={os.environ.get('REVIEW_PASS_ACTIVE')}\\n")
    f.write(f"path={os.getcwd()}/file.txt\\n")
    f.write(prompt)
""",
        )
        run = self.run_pass("codex", str(self.repo), self.head, self.base, str(self.out), str(self.brief))
        self.assertEqual(run.returncode, 0, run.stderr)
        text = self.out.read_text(encoding="utf-8")
        self.assertIn("active=1\n", text)
        self.assertIn("path=file.txt\n", text)
        self.assertIn("launch no other reviewers; there is no network", text)
        self.assertIn("Review brief body.", text)

    def test_gemini_sets_active_env_adds_preamble_and_strips_clone_path(self):
        make_exe(
            self.bin / "agy",
            """#!/usr/bin/env python3
import json, os, sys
prompt = next(a[3:] for a in sys.argv[1:] if a.startswith("-p="))
response = f"active={os.environ.get('REVIEW_PASS_ACTIVE')}\\npath={os.getcwd()}/file.txt\\n{prompt}"
print(json.dumps({"status": "SUCCESS", "response": response, "duration_seconds": 1, "usage": {"total_tokens": 10}}))
""",
        )
        run = self.run_pass("gemini", str(self.repo), self.head, self.base, str(self.out), str(self.brief))
        self.assertEqual(run.returncode, 0, run.stderr)
        text = self.out.read_text(encoding="utf-8")
        self.assertIn("active=1\n", text)
        self.assertIn("path=file.txt\n", text)
        self.assertIn("launch no other reviewers; there is no network", text)
        self.assertIn("Review brief body.", text)

    def test_claude_reviews_the_diff_read_only_on_subscription(self):
        make_exe(
            self.bin / "claude",
            """#!/usr/bin/env python3
import os, sys
from pathlib import Path
args = sys.argv
assert "ANTHROPIC_API_KEY" not in os.environ
assert os.environ["REVIEW_PASS_ACTIVE"] == "1"
print(args[args.index("--model") + 1])
assert args[args.index("--effort") + 1] == "high"
assert "--restricted" in args and "--strict-mcp-config" in args
assert set(args[args.index("--tools") + 1].split(",")) == {"Read", "Glob", "Grep"}
diff = Path(args[args.index("--add-dir") + 1]) / "change.diff"
prompt = sys.stdin.read()
assert diff.name in prompt and "Review brief body." in prompt
assert "-base\\n+head" in diff.read_text()
print(Path.cwd() / "file.txt")
""",
        )
        self.env["ANTHROPIC_API_KEY"] = "must-not-be-used"
        self.env.pop("ANTHROPIC_MODEL", None)
        for override in (None, "requested-model"):
            if override:
                self.env["ANTHROPIC_MODEL"] = override
            expected = override or "claude-opus-5-6"
            run = self.run_pass("claude", str(self.repo), self.head, self.base, str(self.out), str(self.brief))
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn(expected, run.stdout)
            self.assertEqual(self.out.read_text().splitlines(), [expected, "file.txt"])


if __name__ == "__main__":
    unittest.main()
