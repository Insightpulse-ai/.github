# .github — Insightpulse-ai org standards

This repository holds organization-wide GitHub metadata for
[Insightpulse-ai](https://github.com/Insightpulse-ai).

## What lives here

| Path | Purpose |
| --- | --- |
| `profile/README.md` | Organization landing page |
| `.github/CODEOWNERS` | Default organization code owners |
| `.github/pull_request_template.md` | Inherited pull request template |
| `.github/ISSUE_TEMPLATE/` | Inherited issue forms |
| `.github/workflows/` | This repository's CI and reusable workflows |
| `agents/` | Organization-level Copilot custom agents |
| `workflow-templates/` | Installable organization workflow templates |
| `CONTRIBUTING.md` | Organization contribution rules |

## Operating rules

- Keep GitHub metadata and governance changes scoped to this repository.
- Preserve inheritance paths and validate workflow or template changes locally.
- Put active workflows in `.github/workflows/` and installable templates in
  `workflow-templates/`.
- Do not add secrets, credentials, tenant identifiers, or machine-specific
  absolute paths.
- Do not weaken branch protection, RBAC, approval, deployment, or security
  gates.
- Keep production mutation behind the owning repository's approved release
  authority.
