#!/usr/bin/env python3
"""Collect read-only Git evidence for weekly reports on Windows, macOS, and Linux."""

from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import json
import os
import re
import shutil
import string
import subprocess
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


NOISE_PATTERNS = [
    re.compile(r"(^|/)\.pnpm-store(/|$)", re.I),
    re.compile(r"(^|/)node_modules(/|$)", re.I),
    re.compile(r"(^|/)\.(idea|vscode)(/|$)", re.I),
    re.compile(r"(^|/)(dist|build|coverage)(/|$)", re.I),
    re.compile(r"(^|/)\.DS_Store$", re.I),
    re.compile(r"(^|/)Thumbs\.db$", re.I),
    re.compile(r"\.iml$", re.I),
]

FALLBACK_SKIP_DIRS = {
    "$RECYCLE.BIN",
    "System Volume Information",
    "proc",
    "sys",
    "dev",
    "run",
    "node_modules",
    ".pnpm-store",
}


def default_since() -> str:
    now = dt.datetime.now().astimezone()
    days_since_saturday = (now.weekday() - 5) % 7
    since = (now - dt.timedelta(days=days_since_saturday)).replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    return since.isoformat()


def fixed_roots() -> list[Path]:
    if os.name != "nt":
        return [Path("/")]

    roots: list[Path] = []
    get_drive_type = ctypes.windll.kernel32.GetDriveTypeW
    for letter in string.ascii_uppercase:
        root = f"{letter}:\\"
        if os.path.exists(root) and get_drive_type(root) == 3:
            roots.append(Path(root))
    return roots


def run(command: list[str]) -> tuple[int, str]:
    completed = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return completed.returncode, completed.stdout


def discover_with_rg(roots: list[Path]) -> list[Path]:
    rg = shutil.which("rg")
    if not rg:
        return []

    command = [
        rg,
        "--hidden",
        "--no-ignore",
        "--files",
        "-g",
        "**/.git/HEAD",
        *[str(root) for root in roots],
    ]
    _, output = run(command)
    repositories = {
        Path(line.strip()).parent.parent.resolve()
        for line in output.splitlines()
        if line.strip() and line.strip() != "<stdin>"
    }
    return sorted(repositories, key=lambda path: str(path).lower())


def discover_with_walk(roots: list[Path]) -> list[Path]:
    repositories: set[Path] = set()
    for root in roots:
        for current, directories, _ in os.walk(root, onerror=lambda _: None):
            directories[:] = [
                name for name in directories if name not in FALLBACK_SKIP_DIRS
            ]
            if ".git" in directories:
                git_dir = Path(current) / ".git"
                if (git_dir / "HEAD").is_file():
                    repositories.add(Path(current).resolve())
                directories.remove(".git")
    return sorted(repositories, key=lambda path: str(path).lower())


def discover_repositories(roots: list[Path]) -> list[Path]:
    repositories = set(discover_with_rg(roots))
    for root in roots:
        if (root / ".git" / "HEAD").is_file():
            repositories.add(root.resolve())
    if repositories or shutil.which("rg"):
        return sorted(repositories, key=lambda path: str(path).lower())
    return discover_with_walk(roots)


def git(repo: Path, arguments: list[str]) -> str:
    _, output = run(
        [
            "git",
            "-c",
            f"safe.directory={repo}",
            "-c",
            "core.quotepath=false",
            "-C",
            str(repo),
            *arguments,
        ]
    )
    return output.strip()


def repository_identity(repo: Path, override: str | None) -> str:
    if override:
        return override
    return git(repo, ["config", "user.email"]) or git(repo, ["config", "user.name"])


def is_noise(path: str) -> bool:
    normalized = path.replace("\\", "/").strip('"')
    return any(pattern.search(normalized) for pattern in NOISE_PATTERNS)


def is_nested_repository(
    repo: Path, relative_path: str, repositories: list[Path]
) -> bool:
    candidate = (repo / relative_path.rstrip("/\\")).resolve()
    for nested in repositories:
        if nested == repo:
            continue
        try:
            nested.relative_to(candidate)
            return True
        except ValueError:
            continue
    return False


def meaningful_status(repo: Path, repositories: list[Path]) -> str:
    status = git(repo, ["status", "--short"])
    kept: list[str] = []
    for line in status.splitlines():
        if len(line) < 4:
            continue
        relative_path = line[3:].strip('"')
        if " -> " in relative_path:
            relative_path = relative_path.split(" -> ", 1)[1].strip('"')
        if is_noise(relative_path):
            continue
        if is_nested_repository(repo, relative_path, repositories):
            continue
        kept.append(line)
    return "\n".join(kept)


def collect(repo: Path, since: str, author_override: str | None) -> dict | None:
    author = repository_identity(repo, author_override)
    arguments = [
        "log",
        f"--since={since}",
        "--no-merges",
        "--date=iso-strict",
        "--pretty=format:__COMMIT__%n%H%n%ad%n%an%n%ae%n%s%n%b",
        "--numstat",
    ]
    if author:
        arguments.append(f"--author={author}")

    log = git(repo, arguments)
    status = meaningful_status(repo, ALL_REPOSITORIES)
    if not log and not status:
        return None
    return {
        "repository": str(repo),
        "authorFilter": author,
        "since": since,
        "gitLogWithNumstat": log,
        "workingTreeStatus": status,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        action="append",
        help="Limit discovery to this root. Repeat for multiple roots.",
    )
    parser.add_argument(
        "--since",
        default=default_since(),
        help="Git-compatible start date or timestamp.",
    )
    parser.add_argument("--author", help="Override the per-repository Git identity.")
    return parser.parse_args()


ALL_REPOSITORIES: list[Path] = []


def main() -> int:
    args = parse_args()
    if not shutil.which("git"):
        print(json.dumps({"error": "git executable not found"}))
        return 1

    roots = [Path(root).expanduser().resolve() for root in args.root] if args.root else fixed_roots()
    started = time.perf_counter()
    global ALL_REPOSITORIES
    ALL_REPOSITORIES = discover_repositories(roots)
    elapsed = round(time.perf_counter() - started, 2)

    activity = [
        result
        for repo in ALL_REPOSITORIES
        if (result := collect(repo, args.since, args.author)) is not None
    ]
    payload = {
        "scan": {
            "roots": [str(root) for root in roots],
            "elapsedSeconds": elapsed,
            "repositoryCount": len(ALL_REPOSITORIES),
            "reportingSince": args.since,
            "platform": sys.platform,
        },
        "repositoriesWithActivity": activity,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
