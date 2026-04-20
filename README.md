# .github — Insightpulse-ai org standards

This repo holds org-wide GitHub metadata for the [Insightpulse-ai](https://github.com/Insightpulse-ai) organization.

## What lives here

| Path | Purpose |
|------|---------|
| `profile/README.md` | Org landing page rendered at [github.com/Insightpulse-ai](https://github.com/Insightpulse-ai) |
| `.github/CODEOWNERS` | Default org-wide code owners |
| `.github/pull_request_template.md` | Default PR template inherited by repos without their own |
| `.github/ISSUE_TEMPLATE/` | Default issue forms inherited by repos without their own |
| `.github/workflows/` | This repo's own CI + reusable workflows callable from sibling repos |
| `CONTRIBUTING.md` | Org-wide contribution rules (branch, commit, bootstrap contract) |

## How GitHub uses this repo

- Content in `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md`, and `.github/CODEOWNERS` is automatically inherited by any org repo that does not define its own version.
- `profile/README.md` renders on the org's public profile page.
- Workflows in `.github/workflows/` run on events in this repo only. To make them org-wide, declare them with `on.workflow_call` and call them from sibling repos.

## See also

- [`CONTRIBUTING.md`](CONTRIBUTING.md) for org-wide contribution rules
- [`profile/README.md`](profile/README.md) for the public landing page content
