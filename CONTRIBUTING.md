# Contributing

These rules apply to every repo in [Insightpulse-ai](https://github.com/Insightpulse-ai).

## Branch convention

- Feature: `feat/<slug>`
- Bugfix: `fix/<slug>`
- Docs: `docs/<slug>`
- Chore: `chore/<slug>`

Rebase on `main` before opening a PR. Keep branches short-lived.

## Commit convention

Conventional Commits. Subject line ≤ 72 characters.

```text
feat|fix|refactor|docs|test|chore(scope): description
```

Examples:

- `feat(registry): add MACAE accelerator entry`
- `fix(odoo): correct OCA pin for account-payment`
- `docs(packages): update pulser-finance-ops spec`
- `chore(ci): add repo-standards workflow`

## Bootstrap contract

Every initial PR on a new content repo ships with:

1. `README.md` with a working Quick Start. A new developer must be able to clone, run one command, and have a working local environment in under 5 minutes.
2. `Makefile` with a `bootstrap` target that sets up everything the Quick Start needs.
3. Root `.env.example` with all required variables documented.
4. `CONTRIBUTING.md` ≤ 50 lines. Prerequisites, setup, commit convention only.
5. `CLAUDE.md` ≤ 200 lines. Path-scoped rules live in `.claude/rules/`.
6. No legacy cruft directories. Start clean. Archived or deprecated content stays in git history, not on disk.

## Upstream-first rule

If Microsoft, OCA, Databricks, or another canonical source ships the capability, we adopt it. We do not fork.

- Pin as dependency (package manifest, submodule, lockfile, `.mcp.json`)
- Build the thin IPAI delta only where PH-specific or composition-specific logic is required
- Never re-author what upstream maintains
- Fork only to carry a temporary patch awaiting upstream merge

## Secrets policy

- Never commit secrets, tokens, passwords, or API keys to git
- Never paste secrets into chat, PR comments, or issue comments
- Runtime secrets live in Azure Key Vault, resolved at runtime via managed identity
- Local development uses `.env` files that are gitignored; `.env.example` ships the shape only

## Deprecated stacks (do not introduce)

| Deprecated | Replacement |
|------------|-------------|
| Supabase (all services) | Azure managed PostgreSQL + Azure Functions |
| n8n | Azure Logic Apps / Azure Functions |
| Vercel | Azure Container Apps |
| Cloudflare (DNS, Workers, Pages, R2) | Azure DNS + Azure Front Door + Azure Blob |
| DigitalOcean | Azure |
| Mailgun | Zoho SMTP |
| Wix | Azure Container Apps + Odoo CMS |
| Mattermost | Slack |
| `insightpulseai.net` | `insightpulseai.com` |
| `microsoft/semantic-kernel`, `microsoft/autogen` | `microsoft/agent-framework` (MAF) |

## Pull requests

- One clear concern per PR
- Link related issues or spec bundles
- Evidence attached for any deploy, migration, or schema change
- Pre-flight where available: `./scripts/repo_health.sh && ./scripts/ci_local.sh`

## Code review

@jgtolentino is the default reviewer on every PR until org membership expands. See `.github/CODEOWNERS` in each repo for path-scoped owners.
