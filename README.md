# .github — Insightpulse-ai org standards

This repo holds org-wide GitHub metadata for the [Insightpulse-ai](https://github.com/Insightpulse-ai) organization.

> **Activation requirement:** this repository must be public for the public
> organization profile and default community-health files to apply across the
> organization. Keep member-only agent governance in `.github-private` instead.

## What lives here

| Path | Purpose |
|------|---------|
| `profile/README.md` | Org landing page rendered at [github.com/Insightpulse-ai](https://github.com/Insightpulse-ai) |
| `agents/` | Organization-level Copilot custom agents available across org repositories |
| `workflow-templates/` | Installable organization workflow templates and their catalog metadata |
| `.github/CODEOWNERS` | Default org-wide code owners |
| `.github/pull_request_template.md` | Default PR template inherited by repos without their own |
| `.github/ISSUE_TEMPLATE/` | Default issue forms inherited by repos without their own |
| `.github/workflows/` | This repo's own CI + reusable workflows callable from sibling repos |
| `instructions/`, `prompts/`, `skills/` | Curated Copilot source catalogs for explicit adoption by owning repos |
| `standards/` | Base policy artifacts and schemas for repository bootstrap |
| `CONTRIBUTING.md` | Org-wide contribution rules (branch, commit, bootstrap contract) |

## How GitHub uses this repo

- Content in `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md`, and `.github/CODEOWNERS` is automatically inherited by any org repo that does not define its own version.
- `profile/README.md` renders on the org's public profile page.
- Agent profiles in `agents/` are organization-level custom agents.
- Workflows in `workflow-templates/` appear in the organization's workflow template catalog; installing one copies it into the consuming repository.
- Workflows in `.github/workflows/` run on events in this repo only. To make them org-wide, declare them with `on.workflow_call` and call them from sibling repos.
- Root `instructions/`, `prompts/`, and `skills/` are source catalogs, not automatic org-wide inheritance. Consumers adopt them under their own `.github/` directory.

## Validation

From this repository root:

```bash
python3 scripts/validate_customizations.py
actionlint -no-color .github/workflows/*.yml workflow-templates/*.yml
npx --yes markdownlint-cli2@0.23.0 '**/*.md'
```

The first command validates catalog layout, frontmatter, workflow-template
metadata, JSON syntax, and portability. The second performs full GitHub Actions
syntax and shell checks. The third enforces the repository's Markdown style.

## See also

- [`CONTRIBUTING.md`](CONTRIBUTING.md) for org-wide contribution rules
- [`profile/README.md`](profile/README.md) for the public landing page content
