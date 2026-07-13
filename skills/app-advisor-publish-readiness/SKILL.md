---
name: app-advisor-publish-readiness
description: Use when assessing Microsoft App Advisor stage progression, Marketplace publish readiness, Partner Center commercial blockers, or REST-first Partner Center automation posture for SaaS, AppSource, Solution Template, managed application, private-offer, or agent offers. Triggers: "App Advisor", "publish stage", "Partner Center readiness", "tax profile", "payout profile", "marketplace blockers", "commercial readiness".
---

# App Advisor Publish Readiness

## Source Authority

- Local strategy:
  - `docs/strategy/foundry-agent-app-advisor.md`
  - `docs/spec/foundry-agent-app-advisor/prd.md`
  - `docs/spec/foundry-agent-app-advisor/plan.md`
- Local commercial reference:
  - `marketplace-publishing/agents/PARTNER_CENTER_KNOWLEDGE_BASE.md`
- Official references:
  - Microsoft App Advisor: <https://www.microsoft.com/en-us/software-development-companies/app-advisor>
  - Partner Center developer docs: <https://learn.microsoft.com/en-us/partner-center/developer/>

## Required Context

Collect these before giving a readiness verdict:

- offer name and offer type
- target stage or requested outcome
- current Partner Center state, if known
- whether the task is advisory only or asks for automation design
- whether the offer is transactable, lead-gen only, or private-offer driven

If the user provides screenshots or copied dashboard text, use those as the current truth for readiness status.

## Use For

- classify a request into `Discover`, `Build`, `Publish`, or `Grow`
- translate App Advisor guidance into repo-local readiness gates
- assess whether a transactable offer is commercially blocked
- separate packaging readiness from Partner Center commercial readiness
- recommend a safe automation surface for Partner Center work
- produce blocker summaries, evidence gaps, and next-action lists

## Do Not Use For

- mutating Partner Center, billing, tax, payout, or submission state
- claiming marketplace readiness without deterministic evidence
- treating App Advisor as certification or production authority
- telling UI code or VS Code extensions to call Partner Center APIs directly
- using archived or community SDKs as the required production dependency path

## Workflow

1. Classify the stage.

- Public App Advisor uses `Discover -> Build -> Publish -> Grow`.
- InsightPulseAI's internal Foundry Agent App Advisor uses `Grow -> Publish -> Build -> Discover`.
- If the user asks for publish readiness, treat it as a `Publish` stage task even when the broader offer still has unresolved `Grow` questions.

2. Determine the offer plane.

- `SaaS` and `Azure Application` offers use Partner Center marketplace flows.
- `M365/Teams` agent-style submissions may remain UI-only, even when marketplace packaging exists elsewhere.
- `Private offer` and `co-sell` readiness are separate lanes from base listing packaging.

3. Check commercial readiness before packaging readiness.

Minimum transactable readiness fields:

- `publisher_agreement_accepted`
- `billing_profile_linked`
- `tax_profile_status`
- `payout_profile_status`
- `profile_assignment_status`
- `enrollment_blockers_count`
- `owner_role_coverage`
- `commercial_readiness`

If any required commercial gate is incomplete, return `blocked` and stop short of publish claims.

4. Separate the two gate families.

- `Commercial readiness` = Partner Center account, billing, tax, payout, profile assignment, role coverage.
- `Packaging readiness` = manifest, listing copy, screenshots, policy URLs, security docs, fulfillment wiring, validation evidence.

Do not collapse these into one status.

5. Choose the automation surface.

- Prefer `Partner Center REST APIs` for backend, CLI, or MCP-safe automation.
- Treat the archived `.NET SDK` as non-strategic.
- Treat community Java and PowerShell SDKs as optional helpers only.
- Keep Partner Center calls inside backend-safe modules, never in extension UI code.
- Preserve human approval gates for publish, billing, metering, and other commercial mutations.

6. Produce a governed output.

Return:

- stage classification
- offer plane
- readiness verdict: `ready`, `blocked`, or `unknown`
- blocker list
- evidence list
- next actions
- automation recommendation
- explicit note that no mutation was performed

## Decision Rules

- App Advisor is a benchmark guidance surface, not a release gate by itself.
- Partner Center commercial readiness is a hard gate for transactable publication.
- Tax profile must be complete before payout setup can be considered complete.
- If Owner-role coverage is missing for tax or payout setup, treat the publish path as blocked.
- If the current state comes from screenshots or copied dashboard text, prefer that over generic assumptions.
- If the task is about deterministic CRUD or submission flows, prefer Graph, marketplace APIs, or explicit REST contracts over Copilot reasoning surfaces.

## Output Template

```markdown
Stage: Publish
Offer plane: <offer type>
Readiness verdict: blocked

Commercial readiness:
- publisher_agreement_accepted: <value>
- billing_profile_linked: <value>
- tax_profile_status: <value>
- payout_profile_status: <value>
- profile_assignment_status: <value>
- enrollment_blockers_count: <value>
- owner_role_coverage: <value>

Packaging readiness:
- <gate>: <value>

Blockers:
- <blocker>

Next actions:
1. <action>
2. <action>

Automation posture:
- Partner Center REST API = primary supported automation surface
- No mutation performed
```

## References

- `references/publish-stage.md`
