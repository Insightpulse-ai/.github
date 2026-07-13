#!/usr/bin/env python3
"""Generate and verify source integrity manifests for local agent artifacts."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path


EXCLUDE_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    ".pytest_cache",
    ".mypy_cache",
    "dist",
    "build",
    "out",
    ".next",
}

EXCLUDE_FILES = {
    ".DS_Store",
    "Thumbs.db",
    "INTEGRITY.json",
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


def is_secret_like(path: Path) -> bool:
    text = path.as_posix().lower()
    name = path.name.lower()
    if name in SECRET_NAMES or name.startswith(".env."):
        return True
    if name.endswith((".pem", ".pfx", ".key")):
        return True
    return any(part in text for part in SECRET_PARTS)


def hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def iter_source_files(root: Path):
    for current, dirs, files in os.walk(root):
        current_path = Path(current)
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS and not is_secret_like(current_path / d)]
        for file_name in files:
            full = current_path / file_name
            rel = full.relative_to(root)
            if file_name in EXCLUDE_FILES or is_secret_like(rel):
                continue
            yield rel


def generate_manifest(root: Path) -> dict:
    files = {}
    for rel in sorted(iter_source_files(root), key=lambda p: p.as_posix()):
        files[rel.as_posix()] = hash_file(root / rel)

    chain = hashlib.sha256()
    for rel, digest in files.items():
        chain.update(rel.encode("utf-8"))
        chain.update(b"\0")
        chain.update(digest.encode("ascii"))
        chain.update(b"\n")

    return {
        "artifact_name": root.name,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "algorithm": "sha256",
        "file_count": len(files),
        "files": files,
        "manifest_hash": chain.hexdigest(),
        "excluded_policy": {
            "secret_like_files": "skipped",
            "generated_artifacts": "skipped",
            "dependency_folders": "skipped",
        },
    }


def verify_manifest(root: Path, manifest_path: Path) -> tuple[bool, list[str]]:
    if not manifest_path.exists():
        return False, [f"MISSING_MANIFEST: {manifest_path}"]

    recorded = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected_files = recorded.get("files", {})
    current = generate_manifest(root).get("files", {})
    errors = []

    for rel, expected_digest in sorted(expected_files.items()):
        if rel not in current:
            errors.append(f"MISSING: {rel}")
        elif current[rel] != expected_digest:
            errors.append(f"MODIFIED: {rel}")

    for rel in sorted(set(current) - set(expected_files)):
        errors.append(f"UNTRACKED: {rel}")

    return len(errors) == 0, errors


def audit_deps(root: Path) -> list[dict]:
    findings: list[dict] = []
    package_json = root / "package.json"
    if package_json.exists() and not is_secret_like(package_json):
        data = json.loads(package_json.read_text(encoding="utf-8"))
        for section in ("dependencies", "devDependencies", "peerDependencies"):
            for package, version in (data.get(section) or {}).items():
                version_text = str(version)
                if version_text in {"*", "latest"} or version_text.startswith(("^", "~")):
                    findings.append({
                        "file": "package.json",
                        "package": package,
                        "version": version_text,
                        "severity": "HIGH" if version_text in {"*", "latest"} else "MEDIUM",
                        "fix": f"pin {package} to an exact reviewed version",
                    })

    requirements = root / "requirements.txt"
    if requirements.exists() and not is_secret_like(requirements):
        for line_no, raw in enumerate(requirements.read_text(encoding="utf-8").splitlines(), start=1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if "==" not in line:
                findings.append({
                    "file": "requirements.txt",
                    "line": line_no,
                    "package": re.split(r"[<>=~!]", line, maxsplit=1)[0],
                    "version": line,
                    "severity": "MEDIUM",
                    "fix": "pin with == or document an approved bounded range",
                })

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Agent artifact integrity helper.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    for command in ("generate", "verify", "audit-deps"):
        child = subparsers.add_parser(command)
        child.add_argument("path")
    subparsers.choices["generate"].add_argument("--output", default="INTEGRITY.json")
    subparsers.choices["verify"].add_argument("--manifest", default="INTEGRITY.json")

    args = parser.parse_args()
    root = Path(args.path).resolve()
    if not root.is_dir():
        raise SystemExit(f"not a directory: {root}")

    if args.command == "generate":
        manifest = generate_manifest(root)
        output = root / args.output
        output.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps({
            "status": "generated",
            "manifest": str(output),
            "file_count": manifest["file_count"],
            "manifest_hash": manifest["manifest_hash"],
        }, indent=2))
        return 0

    if args.command == "verify":
        passed, errors = verify_manifest(root, root / args.manifest)
        print(json.dumps({
            "status": "verified" if passed else "failed",
            "errors": errors,
        }, indent=2))
        return 0 if passed else 1

    findings = audit_deps(root)
    print(json.dumps({
        "status": "passed" if not findings else "findings",
        "findings": findings,
    }, indent=2))
    return 1 if any(f["severity"] == "HIGH" for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
