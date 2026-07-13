---
name: google-partners-readiness-review
description: Review W9 Studio Google Partners readiness for account identity, badge claims, third-party policy, and launch guardrails.
---

# Google Partners Readiness Review

Use this skill when reviewing W9 Studio / InsightPulseAI Google Partners, Google Ads manager-account, agency GTM credential, Partner badge, or third-party Google Ads management readiness.

## Scope

This skill validates that Google Partners is treated as an agency / third-party Google Ads capability track, not as Google for Startups Cloud Program evidence, Google Cloud credits, Google Workspace, grant funding, or ISV Startup Springboard evidence.

## Source Files

Review these files first:

- `programs/google-startups/w9studio/google-partners-evaluation.md`
- `docs/runbooks/google-partners-readiness.md`
- `programs/google-startups/w9studio/google-ads-gtm-evaluation.md`
- `docs/runbooks/google-ads-launch-readiness.md`
- `programs/google-startups/w9studio/google-for-startups-application.md`
- `programs/google-startups/w9studio/google-workspace-evaluation.md`

## Review Checklist

- Google Partners is classified as agency / third-party Google Ads capability.
- Google Partners is not called startup funding, Google Cloud credits, Workspace, or ISV Startup Springboard evidence.
- Production Ads/Partners identity uses `business@w9studio.net` or another `@w9studio.net` admin identity.
- Production owner is not personal Gmail.
- Required account type is Google Ads manager account.
- Sign-up path assumes admin access to the manager account representing W9 Studio.
- Joining Google Partners is treated as Member path, not automatic Partner badge.
- Partner badge is not claimed or displayed unless awarded.
- Partner badge thresholds are tracked separately:
  - 70% optimization score
  - $10,000 USD 90-day managed ad spend
  - 50% account strategists certified in Google Ads, capped at 100 users
  - at least one certification in each product area with campaign spend of $500 USD or more in 90 days
- Premier Partner is not claimed unless Google ranks the company in the top 3% for the country after Partner requirements are met.
- Third-party policy is documented before managing client ad accounts.
- Separate Google Ads child account is used for each end advertiser.
- Materials do not imply Google sponsorship or endorsement of W9 Studio products or services.
- Startup application materials remain product-first and do not reposition W9 as a generic agency.

## Output

Return:

- classification verdict
- badge-claim risk
- account-identity gaps
- third-party policy gaps
- launch blockers
- approved next safe step
- files or evidence checked

Do not create Ads accounts, register for Google Partners, accept terms, claim badge status, display badge assets, launch spend, attach payment methods, or mutate ad/analytics/tagging/CRM systems from this skill.
