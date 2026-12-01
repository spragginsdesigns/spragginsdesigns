"""Replay a usage pause before and after the resume fix.

A worker commits a fix it hasn't pushed and leaves a test log on disk, then
pauses. Before the fix, cleanup deleted its checkout and the resumed worker got
a fresh clone. After the fix, a requeue keeps the session and its checkout
together, so the resumed worker finds both pieces of work.
"""

import shutil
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


EVIDENCE = "checked the fix locally\n"


def work_then_pause(root, upstream):
    """The worker's commit and log exist only in its own checkout."""
    workspace = root / "worker"
    git(root, "clone", "--quiet", str(upstream), str(workspace))
    (workspace / "fix.txt").write_text("the fix\n", encoding="utf-8")
    git(workspace, "add", "fix.txt")
    git(workspace, "commit", "-qm", "Local fix")
    (workspace / "check.log").write_text(EVIDENCE, encoding="utf-8")
    return {"session_commit": git(workspace, "rev-parse", "HEAD"), "workspace": workspace}


def requeue(root, upstream, job, *, keep_workspace):
    """Where the resumed worker lands."""
    if keep_workspace:
        return job["workspace"]
    shutil.rmtree(job["workspace"])
    fresh = root / "worker"
    git(root, "clone", "--quiet", str(upstream), str(fresh))
    return fresh


def what_the_resumed_worker_sees(checkout, job):
    has_commit = git(checkout, "rev-parse", "HEAD") == job["session_commit"]
    log = checkout / "check.log"
    has_log = log.exists() and log.read_text(encoding="utf-8") == EVIDENCE
    return has_commit, has_log


def replay(root, *, keep_workspace):
    upstream = root / "upstream"  # Never receives the worker's commit.
    upstream.mkdir()
    git(upstream, "init", "-q")
    git(upstream, "commit", "--allow-empty", "-qm", "Starting point")
    job = work_then_pause(root, upstream)
    checkout = requeue(root, upstream, job, keep_workspace=keep_workspace)
    return what_the_resumed_worker_sees(checkout, job)


if __name__ == "__main__":
    for label, keep in [("Before the fix", False), ("After the fix", True)]:
        with TemporaryDirectory() as directory:
            has_commit, has_log = replay(Path(directory), keep_workspace=keep)
        print(f"{label}: remembered commit = {has_commit}, test log = {has_log}")
        if (has_commit, has_log) != (keep, keep):
            raise SystemExit(f"Unexpected Git state: {label}")
