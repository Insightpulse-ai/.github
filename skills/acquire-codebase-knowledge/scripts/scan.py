#!/usr/bin/env python3
"""Evidence-only repository scan for codebase onboarding docs."""

from __future__ import annotations

import argparse
import collections
import os
import subprocess
from pathlib import Path


SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".next",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "dist",
    "build",
    "out",
    "coverage",
    ".pytest_cache",
    ".mypy_cache",
}

SECRET_NAMES = {
    ".env",
    ".env.local",
    ".env.development",
    ".env.production",
    ".env.test",
}

SECRET_PARTS = (
    "credential",
    "credentials",
    "client-secret",
    "client_secret",
    "private-key",
    "private_key",
)

MANIFEST_NAMES = {
    "package.json",
    "pnpm-workspace.yaml",
    "yarn.lock",
    "package-lock.json",
    "pyproject.toml",
    "requirements.txt",
    "poetry.lock",
    "go.mod",
    "Cargo.toml",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "composer.json",
    "Gemfile",
    "Dockerfile",
    "docker-compose.yml",
    "docker-compose.yaml",
    "azure-pipelines.yml",
    "azure-pipelines.yaml",
}


def run_git(root: Path, args: list[str]) -> str:
    proc = subprocess.run(
        ["git", *args],
        cwd=root,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    return proc.stdout.strip()


def is_secret_like(path: Path) -> bool:
    name = path.name.lower()
    if name in SECRET_NAMES or name.startswith(".env."):
        return True
    if name.endswith((".pem", ".pfx", ".key")):
        return True
    return any(part in str(path).lower() for part in SECRET_PARTS)


def iter_files(root: Path):
    for current, dirs, files in os.walk(root):
        current_path = Path(current)
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not is_secret_like(current_path / d)]
        for file_name in files:
            full = current_path / file_name
            rel = full.relative_to(root)
            if is_secret_like(rel):
                continue
            yield rel


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan a repo for codebase documentation evidence.")
    parser.add_argument("--output", default="docs/codebase/.codebase-scan.txt")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    output = (root / args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    files = sorted(iter_files(root), key=lambda p: p.as_posix())
    suffix_counts = collections.Counter(p.suffix.lower() or "[no extension]" for p in files)
    top_dirs = collections.Counter((p.parts[0] if len(p.parts) > 1 else ".") for p in files)
    manifests = [p for p in files if p.name in MANIFEST_NAMES or p.as_posix().startswith(".github/workflows/")]

    churn = collections.Counter()
    git_names = run_git(root, ["log", "--name-only", "--pretty=format:", "-n", "200"])
    for line in git_names.splitlines():
        line = line.strip()
        if line and not is_secret_like(Path(line)):
            churn[line] += 1

    lines = [
        "# Codebase Scan",
        "",
        f"root: {root.name}",
        f"git_branch: {run_git(root, ['rev-parse', '--abbrev-ref', 'HEAD']) or '[unknown]'}",
        f"git_commit: {run_git(root, ['rev-parse', '--short=12', 'HEAD']) or '[unknown]'}",
        f"tracked_dirty_count_hint: {len(run_git(root, ['status', '--short']).splitlines())}",
        f"scanned_file_count: {len(files)}",
        "",
        "## Top Directories",
    ]
    lines.extend(f"- {name}: {count}" for name, count in top_dirs.most_common(40))
    lines.extend(["", "## File Types"])
    lines.extend(f"- {suffix}: {count}" for suffix, count in suffix_counts.most_common(40))
    lines.extend(["", "## Manifests And Workflow Files"])
    lines.extend(f"- {p.as_posix()}" for p in manifests[:200])
    lines.extend(["", "## High-Churn Files From Last 200 Commits"])
    lines.extend(f"- {path}: {count}" for path, count in churn.most_common(60))
    lines.extend(["", "## Notes", "- Secret-like files and generated dependency folders were skipped."])

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
