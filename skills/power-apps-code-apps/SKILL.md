---
name: power-apps-code-apps
description: Use when building, scaffolding, extending, or deploying Power Apps code apps using the Microsoft `power-platform-skills` code-apps plugin, especially connector-first architecture, generated services in `src/generated/`, `npx power-apps` CLI workflows, `degit` scaffolding, and plugin skill routing for Dataverse, SharePoint, Teams, Excel, OneDrive, Office 365, Azure DevOps, and Copilot Studio connectors. Triggers: "power apps code app", "code apps plugin", "npx power-apps", "add-data-source", "connector-first", "src/generated", "degit power apps".
---

# Power Apps Code Apps

## Source Authority

- Official upstream plugin guidance:
  - `https://github.com/microsoft/power-platform-skills/blob/main/plugins/code-apps/AGENTS.md`
- Supporting local references:
  - `references/architecture-and-cli.md`
  - `references/skill-routing.md`

Treat this as the operating doctrine for the Power Apps code-apps plugin lane.

## Use For

- scaffold a new Power Apps code app
- add connectors and data sources the plugin-supported way
- explain connector-first runtime constraints
- use generated TypeScript models and services correctly
- choose the right add-* code-app skill lane
- document CLI, build, and deploy flow for code apps

## Do Not Use For

- using direct HTTP calls for runtime data access in code apps
- hand-rolling data access instead of generated services
- using `git clone` or manual file-copy scaffolding for new code apps
- wrapping normal `npx power-apps` commands in unnecessary PowerShell helpers

## Required Context

Collect these before giving implementation guidance:

- whether the task is scaffold, add connector, build, or deploy
- target connector or data source
- whether the app already exists
- whether the user needs local plugin behavior or repo-local translated guidance
- whether a memory-bank or equivalent project state file is being used

## Workflow

1. Start with the plugin lane.

- new app: `/create-code-app`
- existing app deploy: `/deploy`
- find connection IDs: `/list-connections`
- connector routing: `/add-datasource`
- specific connector lane if known

2. Preserve the connector-first principle.

- Power Apps code apps run in a sandbox.
- External data access must go through Power Platform connectors.
- Do not design runtime flows around `fetch`, `axios`, Graph, or raw HTTP APIs.

3. Use generated services.

- `npx power-apps add-data-source` generates typed assets in `src/generated/`
- always prefer the generated models and services for data access

4. Use the native CLI flow.

- run `npx power-apps <verb>` from the project directory
- use `add-data-source`, `list-connections`, and `push` as the primary verbs

5. Scaffold correctly.

- for new apps, use `npx degit microsoft/PowerAppsCodeApps/templates/vite {folder} --force`
- do not substitute `git clone` or ad hoc manual scaffolding

6. Validate changes through plugin-style checks.

- verify the correct connector skill was used
- verify connector-first guardrails remain intact
- test the relevant `npx power-apps` commands

## Decision Rules

- Direct HTTP access is the wrong integration model for code apps.
- Generated services under `src/generated/` are the default data-access surface.
- `npx power-apps` commands should run directly from the project directory.
- Code-app connector requests should route to the most specific add-* skill
  available.
- Copilot Studio connector requests should route to the narrower local
  `code-apps-mcscopilot` skill.

## Output Template

```markdown
Task lane: <scaffold|add-connector|build|deploy>
Connector posture: <connector-first>
Generated assets:
- src/generated/models/
- src/generated/services/
Primary CLI:
- npx power-apps <verb>

Specific skill lane:
- <skill>
```

## References

- `references/architecture-and-cli.md`
- `references/skill-routing.md`
