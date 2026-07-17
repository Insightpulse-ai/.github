---
name: google-ads-gtm-review
description: Review W9 Studio Google Ads go-to-market plans for classification, tracking, identity, budget, and production-write guardrails.
---

# Google Ads GTM Review

Use this skill when reviewing W9 Studio / InsightPulseAI Google Ads, Accelerate with Google, Skillshop, Think with Google, or paid acquisition planning.

## Scope

This skill validates that Google Ads work is treated as GTM and paid acquisition, not as Google Cloud startup credits, Google Workspace, grant funding, or ISV Startup Springboard evidence.

## Canonical Source Files

Review these files first:

- [Paid-media campaign lane](https://github.com/Insightpulse-ai/web/blob/main/inventory/marketing/w9-ads-campaign-lane.yaml)
- [W9 campaign strategy](https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/docs/w9-30-month-campaign-strategy.md)
- [Canonical W9 brand facts](https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/creative-ops/brand-facts.json)
- [Creative operations boundary](https://github.com/Insightpulse-ai/web/blob/main/apps/w9studio-landing/creative-ops/README.md)
- [Activation evidence issue](https://github.com/Insightpulse-ai/web/issues/66)

## Explicit Source State

| Capability | State |
|---|---|
| Google Ads launch-readiness packet | `not_present_not_built` |
| Google creative-production learning path | `not_present_not_built` |
| Google Partners evaluation and readiness packet | `not_present_not_built` |
| Google for Startups application evidence | `not_present_not_built` |
| Google Workspace evaluation evidence | `not_present_not_built` |

Do not infer readiness from removed or hypothetical paths. Missing capabilities
remain launch blockers until a repo-owned source and evidence packet exists.

## Review Checklist

- Google Ads is classified as paid acquisition / GTM, not startup funding.
- Promotional ad credits are not called Google Cloud credits, grant income, or startup benefits.
- Production Ads ownership uses `business@w9studio.net` or another `@w9studio.net` admin identity, not personal Gmail.
- Campaign launch is blocked until GA4, Google tag, conversion actions, waitlist signup, booking inquiry, contact clicks, privacy policy, budget cap, landing pages, and Search Console/sitemap readiness are addressed.
- Search is the first paid campaign type for high-intent local demand.
- YouTube / Demand Gen is used only after creative proof assets are ready.
- Display remarketing is scoped to known site engagement such as rates, location, FAQ, and waitlist pages.
- Performance Max is later-phase only after conversion tracking and creative assets are validated.
- Shopping is deferred unless Merchant Center / product catalog / bookable packages exist.
- App campaigns are deferred unless a real W9 / InsightPulseAI app exists.
- Production CRM, Odoo, D365, Dataverse, or Power Platform writeback remains approval-gated.
- Google Partners is classified as agency / third-party capability, not cloud credits.
- Production Ads/Partners identity uses `@w9studio.net`, not personal Gmail.
- Partner badge is not claimed unless awarded.
- Partner badge requirements are tracked separately: optimization score, 90-day managed spend, and Skillshop certifications.
- Google Partners materials are not mixed into Google for Startups Cloud Program evidence.
- Third-party policy posture is documented before managing client ad accounts.
- Separate Google Ads child accounts are used per end advertiser.

## Output

Return:

- classification verdict
- readiness gaps
- launch blockers
- approved next safe step
- files or evidence checked

Do not launch campaigns, create accounts, set budgets, attach payment methods, or mutate ad/analytics/tagging/CRM systems from this skill.
