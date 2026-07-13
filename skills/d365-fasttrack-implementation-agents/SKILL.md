---
name: d365-fasttrack-implementation-agents
description: Use when evaluating, summarizing, routing, or adapting Microsoft Dynamics 365 FastTrack implementation agent assets, especially the Release Planner Helper Agent and Trace Parser Agent from `microsoft/Dynamics-365-FastTrack-Implementation-Assets/Agents/Implementation Agents`. Triggers: "Implementation Agents", "Release Planner Helper Agent", "Trace Parser Agent", "FastTrack implementation agents", "Dynamics-365-FastTrack-Implementation-Assets".
---

# D365 FastTrack Implementation Agents

## Source Authority

- Upstream source:
  - `microsoft/Dynamics-365-FastTrack-Implementation-Assets/Agents/Implementation Agents`
- Local references:
  - `references/agent-catalog.md`
  - `references/repo-shape-and-caveats.md`

If the request depends on current access, downloadability, licensing, or live
Microsoft Learn state, verify it before treating it as current truth.

## Use For

- summarize the FastTrack implementation-agent repo segment
- compare the Release Planner Helper Agent and Trace Parser Agent
- explain which implementation agent fits planning vs diagnostics work
- capture component shape before creating a repo-local summary or design note
- preserve Microsoft caveats when discussing these assets internally

## Do Not Use For

- treating the sample repo as production-ready
- claiming Microsoft operates or supports deployed instances
- assuming a user already has the required licensing or Copilot Studio capacity
- copying upstream code or deployment logic into governed product surfaces
- inferring capabilities not stated in the repo README or linked Learn docs

## Required Context

Collect these before answering:

- request type: discovery, comparison, adoption summary, or architecture note
- target outcome: planning automation, performance diagnostics, or both
- whether the user wants repo-shape detail or only agent-level summary
- whether the question is about current access or availability

## Workflow

1. Classify the lane.

- `Agent comparison` or `fit`: use `references/agent-catalog.md`
- `Repo structure`, `components`, `disclaimer`, or `licensing`: use
  `references/repo-shape-and-caveats.md`

2. Preserve scope boundaries.

- These are implementation agents, not product-feature agents.
- Keep them framed as cross-functional delivery aids for implementation teams.

3. Preserve Microsoft caveats.

- Keep the sample/reference-code disclaimer.
- Keep the note that customers are responsible for deployment and operations.
- Keep the non-production-ready warning when discussing adoption.

4. Answer at the right altitude.

- `Discovery`: identify the relevant agent and why.
- `Comparison`: contrast planning vs diagnostics responsibilities and
  components.
- `Drafting`: produce a concise internal summary with explicit caveats.

5. Escalate recency-sensitive claims.

- If the user asks whether access is open, whether docs are current, or whether
  the agent is officially available now, re-verify against live Microsoft
  sources.

## Decision Rules

- Prefer the Release Planner Helper Agent for release-wave analysis, feature
  discovery, and work-item creation discussions.
- Prefer the Trace Parser Agent for F&O performance troubleshooting and trace
  analysis discussions.
- Use both references when the user asks for the overall implementation-agent
  portfolio.
- Keep repo assets distinct from the broader Learn guidance corpus: this skill
  is for concrete reference assets and component shapes, not general methodology.

## Output Template

```markdown
Agent lane: <release planning|trace diagnostics|portfolio>
Primary asset: <agent or folder>
Why it fits:
- <point>
- <point>

Component shape:
- <component>
- <component>

Caveats:
- <licensing, access, or sample-code caveat>

Suggested next step:
- <specific repo folder, Learn doc, or local design action>
```

## References

- `references/agent-catalog.md`
- `references/repo-shape-and-caveats.md`
