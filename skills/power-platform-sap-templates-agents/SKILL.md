---
name: power-platform-sap-templates-agents
description: Use when evaluating, summarizing, routing, or adapting Microsoft Power Platform and SAP templates or prebuilt agents, especially Templates-for-Power-Platform, SAP Procurement template, SAP Setup Assistant, Integration assistant for SAP solutions, and Account assistant for SAP solutions. Triggers: "Templates for Power Platform", "Power Platform and SAP", "SAP Procurement template", "SAP Setup Assistant", "Integration assistant for SAP solutions", "Account assistant for SAP solutions".
---

# Power Platform SAP Templates And Agents

## Source Authority

- Microsoft Learn article:
  - `What are templates and prebuilt agents for Microsoft Power Platform and SAP?`
- Local repo context:
  - `docs/power-platform/power-platform-and-odoo.md`
  - `docs/power-platform/publisher-prefix-decision.md`
- Local skill references:
  - `references/templates-vs-agents.md`
  - `references/operating-posture.md`

Treat the Microsoft source as the upstream baseline for Power Platform + SAP
templates and agents. Treat local Odoo notes as translation context only, not
as proof that Pulser adopts SAP or Power Platform dependencies.

## Use For

- explain what Microsoft means by templates versus prebuilt agents
- route a request to the right Microsoft asset family
- summarize the supported SAP-related Power Platform templates
- summarize the Integration assistant and Account assistant roles
- preserve support and administration caveats when discussing these assets
- translate Microsoft SAP patterns into local benchmark language without
  implying runtime adoption

## Do Not Use For

- claiming these assets are IPAI-owned
- treating SAP as the adopted runtime authority for this repo
- assuming customer-specific deployment, support scope, or licensing beyond what
  the Microsoft article states
- copying Microsoft asset code or content into governed product surfaces
- blurring benchmark/reference use with adoption decisions

## Required Context

Collect these before answering:

- request type: discovery, comparison, design guidance, or local translation
- whether the user cares about templates, agents, or both
- whether the user wants the Microsoft baseline or the Pulser/Odoo translation
- whether the question is about support, administration, or solution design

## Workflow

1. Classify the asset family.

- `templates`: use `references/templates-vs-agents.md`
- `agents`: use `references/templates-vs-agents.md`
- `support`, `admin`, or `team posture`: use `references/operating-posture.md`

2. Preserve the baseline split.

- Templates are frameworks for configuring, deploying, and managing SAP
  solutions on Power Platform.
- Agents are LLM-based assistants that help identify SAP tasks such as BAPIs,
  RFCs, and table reads.

3. Preserve the support posture.

- The source says templates and agents are published `as is`.
- Support is routed through `Templates for Power Platform` on GitHub.

4. Preserve the admin posture.

- The source recommends a centralized, knowledgeable team spanning Power
  Platform and SAP roles.

5. Keep local translation bounded.

- If mapping into Pulser, use the repo's Odoo translation notes as benchmark
  language only.
- Do not imply SAP, Dataverse, or Power Platform becomes the adopted runtime
  stack unless a repo ADR or spec says so.

## Decision Rules

- Prefer templates when the request is about solution structure, deployment
  scaffolding, or workflow composition.
- Prefer agents when the request is about discovering SAP-specific integration
  operations or translating business goals into system tasks.
- Use both references when the user asks for the overall Microsoft Power
  Platform + SAP acceleration surface.
- Keep support, GitHub access, and centralized-team guidance in the answer when
  the user asks about operationalization.

## Output Template

```markdown
Asset family: <templates|agents|both>
Primary Microsoft surface: <template or agent family>
Why it fits:
- <point>
- <point>

Key posture:
- <support/admin/boundary point>
- <support/admin/boundary point>

Local translation note:
- <benchmark-only or Odoo translation note>

Suggested next step:
- <specific template, assistant, or local doc>
```

## References

- `references/templates-vs-agents.md`
- `references/operating-posture.md`
