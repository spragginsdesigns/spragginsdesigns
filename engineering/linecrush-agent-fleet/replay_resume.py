"""Replay what a resumed session can see in a fresh or retained Git checkout."""

from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def git(directory, *args):
    result = run(
        ["git", "-c", "user.name=Example Worker", "-c", "user.email=worker@example.invalid",
         "-c", "commit.gpgSign=false", "-c", "core.hooksPath=unused-example-hooks", *args],
        cwd=directory, check=True, capture_output=True, text=True,
    )
    return result.stdout.strip()


def replay(root):
    # "upstream" never receives the worker's commit.
    upstream = root / "upstream"
    upstream.mkdir()
    git(upstream, "init", "-q")
    git(upstream, "commit", "--allow-empty", "-qm", "Starting point")

    workspace = root / "worker"
    git(root, "clone", "--quiet", str(upstream), str(workspace))
    (workspace / "fix.txt").write_text("the fix\n", encoding="utf-8")
    git(workspace, "add", "fix.txt")
    git(workspace, "commit", "-qm", "Local fix")
    remembered_commit = git(workspace, "rev-parse", "HEAD")
    evidence = "checked the fix locally\n"
    (workspace / "check.log").write_text(evidence, encoding="utf-8")

    fresh = root / "fresh"
    git(root, "clone", "--quiet", str(upstream), str(fresh))
    for label, checkout in [("Fresh clone", fresh), ("Original checkout", workspace)]:
        has_commit = git(checkout, "rev-parse", "HEAD") == remembered_commit
        log = checkout / "check.log"
        has_log = log.exists() and log.read_text(encoding="utf-8") == evidence
        print(f"{label}: remembered HEAD = {has_commit}, local evidence = {has_log}")
        expected = checkout == workspace
        if (has_commit, has_log) != (expected, expected):
            raise RuntimeError(f"Unexpected Git state in {label}")


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        replay(Path(directory))
