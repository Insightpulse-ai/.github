# Copilot Skill Upstreams

## Upstream Roles

| Upstream | Role | Use it for | Treat as |
| --- | --- | --- | --- |
| MicrosoftDocs/Agent-Skills | Microsoft-authored curated skill corpus | role-based bundles, Azure-oriented skill taxonomy, baseline structure | baseline authority for bundle patterns |
| microsoft/power-platform-skills | Microsoft-authored plugin marketplace for Power Platform | Power Pages, model apps, code apps, canvas apps, PAC CLI-centered plugin workflows | Microsoft-authored domain-specific marketplace |
| github/awesome-copilot | Community catalog and marketplace | discovery, examples, plugins, hooks, workflows, broad customization patterns | inspect-before-adopt reference |

## MicrosoftDocs Agent-Skills Notes

- The repository explicitly provides curated bundles in `docs/BUNDLES.md`.
- The bundle model is role-based and designed to help users get started quickly.
- The recommended path is progressive: start with a basic bundle, then add specialized bundles.
- The repository also documents compatibility across multiple AI coding assistants and recommends `.github/skills/` for GitHub Copilot.

### Full-Stack Azure Bundle

The `☁️ Full-Stack Azure Bundle` in `docs/BUNDLES.md` is not a narrow curated
subset. The bundle text says it is:

- for Azure architects and senior engineers
- complete coverage for comprehensive Azure expertise
- effectively all skills from the repository

The installation guidance shown there is to clone the repo and copy the entire
`skills/` folder into a discovered skill location, for example:

```bash
git clone https://github.com/MicrosoftDocs/agent-skills.git
cp -r agent-skills/skills/* ~/.copilot/skills/
```

Use this bundle when:

- the user explicitly wants full Azure coverage
- the audience is an architect or senior engineer
- breadth is more important than tight context focus

Avoid recommending it by default when:

- the task is repo-scoped and narrow
- context budget matters more than breadth
- a smaller role-based bundle or local skill is sufficient

Use this source when:

- you need a conservative starting set
- you want role-based bundle taxonomy
- you need Microsoft-aligned Azure service coverage
- you want a portable `SKILL.md`-style reference model

### DevOps & Automation Bundle

The `DevOps & Automation Bundle` in `docs/BUNDLES.md` is a role-focused bundle
for delivery, platform, and automation work. The bundle text says it is:

- for DevOps engineers and platform teams
- focused on CI/CD, monitoring, and automation

The listed skills span a broad delivery and platform toolchain rather than a
single service family. The bundle includes examples across areas such as:

- Azure DevOps, Azure Boards, Azure Artifacts, and Azure Automation
- Azure App Service, Azure Functions, AKS, Container Apps, and ACR
- Azure Monitor, Managed Grafana, Chaos Studio, and Network Watcher
- Azure Cost Management, Key Vault, Defender for Cloud, and App Configuration

Use this bundle when:

- the user explicitly asks for the DevOps or automation bundle
- the audience is a DevOps engineer, SRE-adjacent platform team, or CI/CD owner
- the task spans delivery pipelines, observability, and platform operations

Avoid recommending it by default when:

- the task is purely app-level and service-specific
- the user needs architecture-wide Azure coverage instead of platform delivery
- a smaller single-service or narrower role bundle is sufficient

## Awesome Copilot Notes

- The repository is a community-created collection of agents, instructions, skills, plugins, hooks, workflows, and related tooling.
- It exposes broader discovery surfaces than MicrosoftDocs Agent-Skills,
  including:
  - repo folders for `agents/`, `instructions/`, `skills/`, `plugins/`,
    `hooks/`, `workflows/`, and `cookbook/`
  - a companion website with full-text search and filtering
  - a `Tools` section for MCP servers and developer tooling
  - a `Learning Hub` for guides and tutorials
- It publishes a machine-readable `llms.txt` for structured listing and search.
- It supports an installable marketplace model through the Copilot CLI plugin
  system.
- The repository explicitly warns that customizations are sourced from
  third-party developers and should be inspected before installation.

### Reviewed Awesome Copilot Skill Candidates

| Skill | Upstream path | Local disposition | Notes |
| --- | --- | --- | --- |
| acquire-codebase-knowledge | `skills/acquire-codebase-knowledge/SKILL.md` | adapted local skill | Use for evidence-only repo onboarding docs. Local version skips secret-like files and keeps repo `AGENTS.md` / SSOT authority above upstream docs. |
| agent-supply-chain | `skills/agent-supply-chain/SKILL.md` | adapted local skill | Use for local agent/skill/plugin integrity manifests and dependency pinning checks. Local version excludes secrets and generated artifacts. |
| premium-frontend-ui | `skills/premium-frontend-ui/SKILL.md` | adapted local skill | Use only when a repo explicitly needs a premium, immersive, or cinematic frontend experience. Local version keeps repo `AGENTS.md`, accessibility, performance, product UX, and release gates authoritative. |

### Awesome Copilot Install Flow

The upstream README shows these commands:

```bash
copilot plugin install <plugin-name>@awesome-copilot
```

If the marketplace is not yet registered:

```bash
copilot plugin marketplace add github/awesome-copilot
copilot plugin install <plugin-name>@awesome-copilot
```

Use these commands as ecosystem reference, not as a default recommendation for
this repo. Prefer translating useful upstream ideas into local artifacts.

Use this source when:

- you want a wider pattern library
- you want examples of plugin packaging or hooks
- you want inspiration for local skill design
- you want to study how community catalogs present install and discovery flows
- you want a searchable website-backed catalog rather than only a GitHub tree
- you want a machine-readable listing for agent ingestion or structured search

## Power Platform Skills Notes

- The repository is Microsoft-authored and focused specifically on Power
  Platform development.
- It is a plugin marketplace for Claude Code and GitHub Copilot rather than a
  generic skill corpus.
- The README documents both a broad quick installer and a narrower manual
  marketplace-add plus single-plugin install flow.
- The current plugin lanes called out in the README are:
  - Power Pages
  - Model Apps
  - Code Apps
  - Canvas Apps
- The installer manages `pac` CLI and marketplace registration.
- The README also documents tool-approval patterns for Claude Code and GitHub
  Copilot CLI, which should still be re-scoped to local repo policy.

Use this source when:

- the task is specifically about Power Platform plugin selection
- the user wants Microsoft-authored plugin-marketplace patterns
- the workflow depends on `pac` CLI-centered development and deployment
- the team wants Power Pages, model-driven app, code app, or canvas app agent
  support

## Local Adaptation Rules

- Prefer translating upstream ideas into local `.github/skills/` artifacts rather than relying on live remote installs.
- Keep upstream content as reference input, not runtime authority.
- If an upstream pattern conflicts with repo-local policy, keep repo-local policy.
- If an upstream item implies mutation, external calls, or credentials, re-scope it to this repo's approval and secret-handling rules.

## Relevant Local Files

- `web/apps/prismalab/BUNDLES.md` already cites both `awesome-copilot` and several MicrosoftDocs Agent-Skills entries as reference inputs.
- `web/apps/prismalab/TOOLS.md` is the right local place to map upstream tools and bundle ideas into product-facing route contracts.

## Official Sources

- MicrosoftDocs Agent-Skills bundles: https://github.com/MicrosoftDocs/Agent-Skills/blob/main/docs/BUNDLES.md
- MicrosoftDocs Agent-Skills DevOps & Automation Bundle: https://github.com/MicrosoftDocs/Agent-Skills/blob/main/docs/BUNDLES.md#-devops--automation-bundle
- MicrosoftDocs Agent-Skills Full-Stack Azure Bundle: https://github.com/MicrosoftDocs/Agent-Skills/blob/main/docs/BUNDLES.md#%EF%B8%8F-full-stack-azure-bundle
- MicrosoftDocs Agent-Skills repository: https://github.com/MicrosoftDocs/Agent-Skills
- Microsoft Power Platform Skills repository: https://github.com/microsoft/power-platform-skills
- Awesome Copilot repository: https://github.com/github/awesome-copilot
- Awesome Copilot site: https://github.github.com/awesome-copilot/
- Awesome Copilot `llms.txt`: https://github.github.com/awesome-copilot/llms.txt
