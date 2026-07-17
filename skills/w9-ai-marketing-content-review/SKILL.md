---
name: w9-ai-marketing-content-review
description: Review W9 Studio Microsoft AI marketing/content artifacts for architecture alignment, phase boundaries, and production-write guardrails.
---

# W9 AI Marketing Content Review

Use this skill when reviewing Microsoft AI marketing/content, campaign,
personalization, or creative-production artifacts.

## Canonical Source Files

- [W9 project context](https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/docs/W9-PROJECT-CONTEXT.md)
- [W9 campaign strategy](https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/docs/w9-30-month-campaign-strategy.md)
- [Canonical W9 brand facts](https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/creative-ops/brand-facts.json)
- [Paid-media campaign lane](https://github.com/Insightpulse-ai/web/blob/main/inventory/marketing/w9-ads-campaign-lane.yaml)

## Explicit Source State

| Capability | State |
|---|---|
| Microsoft AI marketing program bundle | `not_present_not_built` |
| Customer Insights campaign/journey implementation | `not_present_not_built` |
| Customer Voice post-shoot implementation | `not_present_not_built` |
| Production personalization runtime evidence | `not_present_not_built` |

Treat these as planning boundaries, not deployed capability or activation
evidence.

## Check

- Microsoft AI marketing page is classified as use-case guidance, not deployment.
- Outcomes map to customer insights, campaign launch, content creation,
  localization, brand consistency, and personalization.
- Solutions map correctly:
  - Microsoft 365 Copilot = buy / productivity
  - Copilot Studio = extend / agents
  - Microsoft Foundry = build / custom AI apps and agents
  - Microsoft Marketplace = partner / future solutions
- Phase 1 CRM intake remains lightweight and app-local.
- No Dynamics/Dataverse writes are introduced in Phase 1.
- Customer Voice remains Phase 3 post-shoot feedback.
- Customer Insights remains Phase 3 campaign/journey path.
- Google Ads remains Phase 4 attribution/spend path only after tracking
  readiness.
- W9 is positioned as AI-native creative production and marketing intelligence,
  not generic agency services.

## Return

1. Blocking issues
2. Non-blocking issues
3. Suggested minimal patch
4. Proceed / hold recommendation
