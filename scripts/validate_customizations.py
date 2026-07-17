#!/usr/bin/env python3
"""Validate the organization GitHub customization catalog using stdlib only."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".json", ".md", ".py", ".yaml", ".yml"}
REQUIRED_TEMPLATE_FIELDS = {"name", "description"}
SECRET_NAME_PARTS = (
    "client-secret",
    "client_secret",
    "credential",
    "private-key",
    "private_key",
)
ACTION_SHA_PATTERN = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")
DOCKER_DIGEST_PATTERN = re.compile(r"^docker://[^@\s]+@sha256:[0-9a-f]{64}$")
PAID_MEDIA_SOURCE_FILES = (
    "skills/google-ads-gtm-review/SKILL.md",
    "skills/w9-ai-marketing-content-review/SKILL.md",
    "instructions/w9-ai-marketing-content.instructions.md",
)
PAID_MEDIA_CANONICAL_SOURCES = (
    "https://github.com/Insightpulse-ai/web/blob/main/inventory/marketing/w9-ads-campaign-lane.yaml",
    "https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/docs/w9-30-month-campaign-strategy.md",
    "https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/creative-ops/brand-facts.json",
    "https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/creative-ops/README.md",
    "https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/docs/W9-PROJECT-CONTEXT.md",
)
PAID_MEDIA_REMOVED_REFERENCES = (
    "programs/google-startups/w9studio/",
    "docs/runbooks/google-ads-launch-readiness.md",
    "docs/runbooks/google-creative-production-learning-path.md",
    "docs/runbooks/google-partners-readiness.md",
    "docs/runbooks/w9-ai-content-creation-for-marketing.md",
    "docs/runbooks/w9-ai-marketing-campaign-ops.md",
    "programs/microsoft-ai/w9studio/",
    "programs/business-processes/w9studio/",
    "programs/crm/w9studio/ai-content-campaign-personalization.md",
)


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def is_secret_like(path: Path) -> bool:
    normalized = relative(path).lower()
    name = path.name.lower()
    return (
        name == ".env"
        or name.startswith(".env.")
        or name.endswith((".key", ".pem", ".pfx"))
        or any(part in normalized for part in SECRET_NAME_PARTS)
    )


def frontmatter(path: Path) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, [f"{relative(path)}: missing YAML frontmatter"]

    try:
        closing = next(index for index, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        return {}, [f"{relative(path)}: unterminated YAML frontmatter"]

    fields: dict[str, str] = {}
    for line in lines[1:closing]:
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = scalar(match.group(2))
    return fields, errors


def require_frontmatter(path: Path, required: set[str]) -> list[str]:
    fields, errors = frontmatter(path)
    if errors:
        return errors
    for field in sorted(required):
        if not fields.get(field):
            errors.append(f"{relative(path)}: missing non-empty frontmatter field '{field}'")
    return errors


def validate_agents() -> tuple[int, list[str]]:
    paths = sorted((ROOT / "agents").glob("*.agent.md"))
    errors: list[str] = []
    if not paths:
        errors.append("agents/: no organization agent profiles found")
    for path in paths:
        errors.extend(require_frontmatter(path, {"name", "description", "tools"}))
    return len(paths), errors


def validate_instructions() -> tuple[int, list[str]]:
    paths = sorted((ROOT / "instructions").glob("*.instructions.md"))
    errors: list[str] = []
    for path in paths:
        fields, current = frontmatter(path)
        errors.extend(current)
        if current:
            continue
        apply_to = fields.get("applyTo", "")
        if not apply_to:
            errors.append(f"{relative(path)}: missing non-empty frontmatter field 'applyTo'")
        elif apply_to.startswith("{") or apply_to.endswith("}"):
            errors.append(f"{relative(path)}: applyTo must use comma-separated globs without braces")
    return len(paths), errors


def validate_skills() -> tuple[int, list[str]]:
    paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
    errors: list[str] = []
    for path in paths:
        fields, current = frontmatter(path)
        errors.extend(current)
        if current:
            continue
        for field in ("name", "description"):
            if not fields.get(field):
                errors.append(f"{relative(path)}: missing non-empty frontmatter field '{field}'")
        if fields.get("name") and fields["name"] != path.parent.name:
            errors.append(
                f"{relative(path)}: skill name '{fields['name']}' does not match directory '{path.parent.name}'"
            )
    return len(paths), errors


def validate_paid_media_source_references() -> tuple[int, list[str]]:
    paths = [ROOT / relative_path for relative_path in PAID_MEDIA_SOURCE_FILES]
    errors: list[str] = []
    content = "\n".join(path.read_text(encoding="utf-8") for path in paths)

    for source in PAID_MEDIA_CANONICAL_SOURCES:
        if source not in content:
            errors.append(f"paid-media skills: missing canonical source {source}")
    for removed in PAID_MEDIA_REMOVED_REFERENCES:
        if removed in content:
            errors.append(f"paid-media skills: removed source reference remains: {removed}")
    if content.count("not_present_not_built") < 9:
        errors.append("paid-media skills: explicit not_present_not_built coverage drifted")

    instruction_fields, current = frontmatter(paths[2])
    errors.extend(current)
    expected_apply_to = {
        "web/apps/w9studio-landing/docs/W9-PROJECT-CONTEXT.md",
        "web/apps/w9studio-landing/docs/w9-30-month-campaign-strategy.md",
        "web/apps/w9studio-landing/creative-ops/**",
        "web/inventory/marketing/w9-ads-campaign-lane.yaml",
    }
    actual_apply_to = set(instruction_fields.get("applyTo", "").split(","))
    if actual_apply_to != expected_apply_to:
        errors.append("paid-media instructions: applyTo must use canonical W9 source paths")

    return len(paths), errors


def validate_prompts() -> tuple[int, list[str]]:
    prompt_dir = ROOT / "prompts"
    paths = sorted(prompt_dir.glob("*.md"))
    errors = [
        f"{relative(path)}: prompt filename must end with .prompt.md"
        for path in paths
        if not path.name.endswith(".prompt.md")
    ]
    return len(paths), errors


def validate_workflow_templates() -> tuple[int, list[str]]:
    template_dir = ROOT / "workflow-templates"
    workflows = sorted(template_dir.glob("*.yml")) + sorted(template_dir.glob("*.yaml"))
    metadata = sorted(template_dir.glob("*.properties.json"))
    errors: list[str] = []

    expected_metadata = {template_dir / f"{path.stem}.properties.json" for path in workflows}
    actual_metadata = set(metadata)
    for path in sorted(expected_metadata - actual_metadata):
        errors.append(f"{relative(path)}: missing metadata for workflow template")
    for path in sorted(actual_metadata - expected_metadata):
        errors.append(f"{relative(path)}: metadata has no matching workflow template")

    for path in metadata:
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{relative(path)}: invalid JSON: {exc}")
            continue
        if not isinstance(value, dict):
            errors.append(f"{relative(path)}: metadata root must be an object")
            continue
        for field in sorted(REQUIRED_TEMPLATE_FIELDS):
            if not isinstance(value.get(field), str) or not value[field].strip():
                errors.append(f"{relative(path)}: missing non-empty string field '{field}'")
        patterns = value.get("filePatterns", [])
        if not isinstance(patterns, list):
            errors.append(f"{relative(path)}: filePatterns must be an array")
            continue
        for pattern in patterns:
            try:
                re.compile(pattern)
            except (TypeError, re.error) as exc:
                errors.append(f"{relative(path)}: invalid filePatterns regex {pattern!r}: {exc}")

    return len(workflows), errors


def validate_action_references() -> tuple[int, list[str]]:
    paths: list[Path] = []
    for directory in (ROOT / ".github" / "workflows", ROOT / "workflow-templates"):
        paths.extend(sorted(directory.glob("*.yml")))
        paths.extend(sorted(directory.glob("*.yaml")))

    count = 0
    errors: list[str] = []
    for path in paths:
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            match = re.match(r"^\s*-?\s*uses:\s*([^\s#]+)", line)
            if not match:
                continue
            reference = scalar(match.group(1))
            count += 1
            if reference.startswith("./"):
                continue
            if ACTION_SHA_PATTERN.fullmatch(reference) or DOCKER_DIGEST_PATTERN.fullmatch(reference):
                continue
            errors.append(
                f"{relative(path)}:{line_number}: external action must use an immutable commit SHA or image digest"
            )
    return count, errors


def validate_active_workflows() -> tuple[int, list[str]]:
    workflow_dir = ROOT / ".github" / "workflows"
    paths = sorted(workflow_dir.glob("*.yml")) + sorted(workflow_dir.glob("*.yaml"))
    errors: list[str] = []
    for path in paths:
        content = path.read_text(encoding="utf-8")
        if not re.search(r"^permissions:\s*$", content, flags=re.MULTILINE):
            errors.append(f"{relative(path)}: active workflow must declare top-level permissions")
    return len(paths), errors


def validate_community_templates() -> tuple[int, list[str]]:
    template_dir = ROOT / ".github" / "ISSUE_TEMPLATE"
    forms = sorted(path for path in template_dir.glob("*.yml") if path.name != "config.yml")
    forms += sorted(path for path in template_dir.glob("*.yaml") if path.name != "config.yaml")
    errors: list[str] = []

    if not (template_dir / "config.yml").is_file():
        errors.append(".github/ISSUE_TEMPLATE/config.yml: issue chooser config is missing")
    if not forms:
        errors.append(".github/ISSUE_TEMPLATE/: no issue forms found")

    for path in forms:
        content = path.read_text(encoding="utf-8")
        for field in ("name", "description", "body"):
            if not re.search(rf"^{field}:\s*\S", content, flags=re.MULTILINE):
                errors.append(f"{relative(path)}: missing non-empty top-level field '{field}'")
        ids = re.findall(r"^\s+id:\s*([^\s#]+)", content, flags=re.MULTILINE)
        duplicates = sorted({identifier for identifier in ids if ids.count(identifier) > 1})
        if duplicates:
            errors.append(f"{relative(path)}: duplicate body id(s): {', '.join(duplicates)}")

    pull_request_template = ROOT / ".github" / "pull_request_template.md"
    if not pull_request_template.is_file() or not pull_request_template.read_text(encoding="utf-8").strip():
        errors.append(".github/pull_request_template.md: pull request template is missing or empty")

    return len(forms), errors


def validate_json() -> tuple[int, list[str]]:
    paths = sorted(
        path
        for path in ROOT.rglob("*.json")
        if ".git" not in path.relative_to(ROOT).parts and not is_secret_like(path)
    )
    errors: list[str] = []
    for path in paths:
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{relative(path)}: invalid JSON: {exc}")
    return len(paths), errors


def validate_portability() -> list[str]:
    errors: list[str] = []
    markers = ("/" + "Users/", "/" + "home/", "C:\\" + "Users\\")
    for path in sorted(ROOT.rglob("*")):
        if is_secret_like(path):
            continue
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if ".git" in path.relative_to(ROOT).parts:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if any(marker in content for marker in markers):
            errors.append(f"{relative(path)}: contains a machine-specific absolute path")
    return errors


def main() -> int:
    errors: list[str] = []
    for required in (ROOT / "AGENTS.md", ROOT / ".github" / "copilot-instructions.md"):
        if not required.is_file() or not required.read_text(encoding="utf-8").strip():
            errors.append(f"{relative(required)}: required control file is missing or empty")
    if (ROOT / "workflows").exists():
        errors.append("workflows/: use workflow-templates/ or .github/workflows/ instead")
    if (ROOT / "ISSUE_TEMPLATE").exists():
        errors.append("ISSUE_TEMPLATE/: organization issue forms belong in .github/ISSUE_TEMPLATE/")
    if (ROOT / "PULL_REQUEST_TEMPLATE.md").exists():
        errors.append("PULL_REQUEST_TEMPLATE.md: use .github/pull_request_template.md")

    counts: dict[str, int] = {}
    for name, validator in (
        ("agents", validate_agents),
        ("instructions", validate_instructions),
        ("skills", validate_skills),
        ("paid_media_sources", validate_paid_media_source_references),
        ("prompts", validate_prompts),
        ("workflow_templates", validate_workflow_templates),
        ("action_references", validate_action_references),
        ("active_workflows", validate_active_workflows),
        ("issue_forms", validate_community_templates),
        ("json_files", validate_json),
    ):
        count, current = validator()
        counts[name] = count
        errors.extend(current)
    errors.extend(validate_portability())

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    summary = ", ".join(f"{name}={count}" for name, count in counts.items())
    print(f"Customization catalog valid: {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
