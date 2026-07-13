---
name: dynamics365-guidance-corpus
description: Use when answering, routing, summarizing, or drafting against Microsoft Dynamics 365 guidance content, especially Success by Design, the business process catalog, Dynamics 365 agent templates, reference architectures, FastTrack, implementation resources, Mavim guidance, and Azure DevOps template guidance. Triggers: "Dynamics 365 guidance", "Success by Design", "business process catalog", "Dynamics 365 agent templates", "reference architecture", "FastTrack", "Mavim", "Azure DevOps template".
---

# Dynamics 365 Guidance Corpus

## Source Authority

- User-provided snapshot of `microsoftdocs-dynamics365-guidance`, centered on
  `guidance/`
- Local skill references:
  - `references/guidance-map.md`
  - `references/agent-templates.md`
  - `references/business-process-catalog.md`

If the request depends on current availability, release timing, or the latest
Microsoft Learn state, verify it before claiming it as current truth.

## Use For

- route a Dynamics 365 question to the right guidance section
- summarize Success by Design stages and implementation-guide topics
- explain the business process catalog structure, naming rules, and process
  families
- summarize available Dynamics 365 agent templates by product and scenario
- distinguish guidance, reference architecture, resource, FastTrack, and product
  documentation surfaces
- draft repo-local summaries, prompts, design notes, and evidence grounded in
  Microsoft guidance
- explain the Azure DevOps business process catalog template and its work-item
  model

## Do Not Use For

- claiming a template is downloadable, GA, or latest without verification
- treating guidance docs as stronger authority than repo-local spec, SSOT, or
  acceptance criteria
- inferring product behavior that the source snapshot does not state
- copying long Microsoft prose verbatim into governed artifacts
- performing Azure DevOps, ERP, or cloud mutations from documentation alone

## Required Context

Collect these before answering:

- product area: Commerce, Customer Service, Customer Insights, Finance,
  Supply Chain, Project Operations, cross-app, or implementation-only
- request type: navigation, comparison, design guidance, implementation
  methodology, process mapping, or agent-template scouting
- whether the user wants doc routing, a decision summary, or draft prose
- whether the question is date-sensitive

## Workflow

1. Classify the request surface.

- `Agent templates`: use `references/agent-templates.md`
- `Business process catalog` or `Azure DevOps template`: use
  `references/business-process-catalog.md`
- `Everything else`: start with `references/guidance-map.md`

2. Narrow to the correct guidance lane.

- `implementation-guide/*` for Success by Design and implementation method
- `business-processes/*` for process hierarchy, naming, and end-to-end process
  mapping
- `reference-architectures/*` for deployment or integration topology
- `resources/*` for implementation assets and product-specific samples
- `fasttrack/*` and `implementation-portal/*` for FastTrack and engagement
  motions
- `develop/*` for CE UI/UX design guidance
- `migrate/*` for on-premises to online migration guidance

3. Preserve documentation status signals.

- If a template article says "not yet available for download" or points to an
  interest form, keep that caveat in the answer.
- Separate `overview`, `implementation guidance`, `reference architecture`, and
  `resource/sample` pages instead of blending them together.

4. Answer at the right altitude.

- `Navigation` request: point to the right section and explain why.
- `Comparison` request: compare products, templates, or process families.
- `Drafting` request: synthesize a concise, reusable summary with caveats.

5. Escalate recency-sensitive claims.

- If the user asks for "latest", "available now", "today", release dates, or
  direct availability status, re-verify against current Microsoft sources.

## Decision Rules

- Prefer the implementation guide for methodology and stage questions.
- Prefer the business process catalog references for process decomposition,
  naming, scenario structure, and Azure DevOps-template questions.
- Prefer the agent-template reference for AI-agent scenario discovery.
- Prefer reference architectures for system-topology and integration-shape
  questions.
- Keep product docs and guidance docs distinct: guidance explains recommended
  approaches; product docs define concrete product behavior.

## Output Template

```markdown
Lane: <implementation guide|business process catalog|agent templates|reference architecture|resources|fasttrack>
Primary section: <path or section name>
Why this section: <one sentence>
Key guidance:
- <point>
- <point>

Caveats:
- <status or recency caveat>

Suggested next step:
- <specific doc or action>
```

## References

- `references/guidance-map.md`
- `references/agent-templates.md`
- `references/business-process-catalog.md`
