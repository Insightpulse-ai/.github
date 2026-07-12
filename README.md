# .github — Insightpulse-ai org standards

This repo holds org-wide GitHub metadata for the [Insightpulse-ai](https://github.com/Insightpulse-ai) organization.

## Agent policy

[`AGENTS.md`](AGENTS.md) is the canonical org-level agent and workspace-control-plane policy. It
resolves the local aggregate-workspace blocker by housing durable policy in the real, pushable
`Insightpulse-ai/.github` repo (the local `Insightpulse-ai/` folder is an editor workspace, not a
repo). It is a **policy source, not automatic runtime inheritance** — repos that need runtime
agent behavior should carry a thin repo-local `AGENTS.md` that references this one. Detailed
cross-repo governance lives in the `Insightpulse-ai/docs` repo under `governance/`.

## What lives here

| Path | Purpose |
|------|---------|
| `profile/README.md` | Org landing page rendered at [github.com/Insightpulse-ai](https://github.com/Insightpulse-ai) |
| `.github/CODEOWNERS` | Default org-wide code owners |
| `.github/pull_request_template.md` | Default PR template inherited by repos without their own |
| `.github/ISSUE_TEMPLATE/` | Default issue forms inherited by repos without their own |
| `.github/workflows/` | This repo's own CI + reusable workflows callable from sibling repos |
| `agents/` | Org-scoped Copilot agent profiles adapted from reviewed upstream patterns |
| `CONTRIBUTING.md` | Org-wide contribution rules (branch, commit, bootstrap contract) |

## How GitHub uses this repo

- Content in `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md`, and `.github/CODEOWNERS` is automatically inherited by any org repo that does not define its own version.
- `profile/README.md` renders on the org's public profile page.
- Workflows in `.github/workflows/` run on events in this repo only. To make them org-wide, declare them with `on.workflow_call` and call them from sibling repos.

## See also

- [`CONTRIBUTING.md`](CONTRIBUTING.md) for org-wide contribution rules
- [`profile/README.md`](profile/README.md) for the public landing page content
