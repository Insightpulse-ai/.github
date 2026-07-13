---
name: model-apps-genpage
description: Use when building, updating, or deploying generative pages (genux) for Power Apps model-driven apps using the Microsoft `power-platform-skills` model-apps plugin, especially `/genpage`, PAC CLI schema generation, React + TypeScript + Fluent page generation, Dataverse DataAPI usage, and optional Playwright verification. Triggers: "genpage", "model apps plugin", "generative page", "genux", "PAC model genpage", "model-driven app page".
---

# Model Apps Genpage

## Source Authority

- Official upstream plugin README:
  - `https://github.com/microsoft/power-platform-skills/blob/main/plugins/model-apps/README.md`
- Local references derived from that README:
  - `references/genpage-workflow.md`
  - `references/prereqs-and-runtime.md`

Treat this as a plugin workflow reference for model-driven app generative pages,
not as a substitute for repo-local ALM or deployment policy.

## Use For

- build or update a generative page for a model-driven Power App
- run a `/genpage`-style workflow manually or translate it into local guidance
- validate PAC CLI and Node prerequisites before generation
- explain how schema generation, code generation, deployment, and verification
  fit together
- document the generated page stack: React, TypeScript, Fluent UI, DataAPI

## Do Not Use For

- assuming the plugin fits Power Pages, canvas apps, or code apps
- skipping PAC auth or environment selection checks
- widening shell permissions without review
- treating generated code as production-ready without validation
- bypassing downstream ALM or solution packaging rules

## Required Context

Collect these before giving implementation guidance:

- target model-driven app and environment
- page type the user wants: grid, cards, dashboard, CRUD, or other layout
- Dataverse table or data source involved
- required interactions: sorting, filtering, charts, editing, CRUD, etc.
- whether the user wants generation only, deployment, or deployment plus browser
  verification

## Workflow

1. Validate prerequisites first.

- Node.js LTS
- PAC CLI version compatible with the plugin flow
- authenticated PAC session
- selected target environment

2. Gather page requirements.

- page type
- Dataverse source entity or entities
- fields and views needed
- behaviors such as sort, filter, cards, charts, or CRUD

3. Generate types and schema.

- Use PAC CLI type generation before writing the page for Dataverse-backed
  entity pages.

4. Generate the page artifact.

- Produce a single-file `.tsx` page
- Keep `export default GeneratedComponent`
- Use `props.dataApi` for typed DataAPI CRUD access
- Use Fluent UI V9 components

5. Deploy only after code review.

- Upload through PAC CLI to the selected app
- Verify the app and page target are correct before upload

6. Verify in browser when requested.

- Use Playwright or equivalent browser verification only after deployment
- Treat browser verification as post-deploy evidence, not code generation

## Decision Rules

- This skill is for model-driven app generative pages only.
- Prefer generation plus review over one-shot unattended deploys.
- Keep the page in a single-file architecture when following the upstream
  plugin’s default shape.
- Treat PAC CLI auth and environment selection as hard gates before upload.
- Use narrow shell allowlists for `pac`, `node`, and only the commands actually
  required.

## Output Template

```markdown
Target app: <name>
Target environment: <url or logical name>
Page type: <grid|cards|dashboard|crud|other>
Data source: <Dataverse table or source>
Workflow:
- validate Node and PAC
- confirm PAC auth and environment
- generate types
- generate `.tsx` page
- review
- upload
- optional browser verification

Primary risks:
- <risk>
- <risk>
```

## References

- `references/genpage-workflow.md`
- `references/prereqs-and-runtime.md`
