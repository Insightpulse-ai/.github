---
name: w9-crm-intake-review
description: Review W9 Studio lightweight CRM intake changes for route compatibility, data contract consistency, and production write guardrails.
---

Use this skill when reviewing CRM intake changes for `web/apps/w9studio-landing`.

## Source Files

Review these first:

- `web/apps/w9studio-landing/server.js`
- `web/apps/w9studio-landing/docs/crm-intake.md`
- `docs/runbooks/w9-crm-intake-phase-plan.md`
- `docs/runbooks/w9-crm-intake-data-contract.md`
- `docs/runbooks/w9-crm-intake-production-guardrails.md`
- `programs/crm/w9studio/phase-1-lightweight-crm-intake.md`

## Checks

- `/api/waitlist-signup` remains compatible.
- `/api/booking-inquiry` remains compatible.
- Lead intake payload uses the canonical schema.
- Status is one of: `new`, `qualified`, `quoted`, `scheduled`, `won`, `lost`.
- UTM/source/referrer fields are captured when available.
- GCLID, GBRAID, and WBRAID are captured when available.
- No Dynamics, Dataverse, Customer Insights, Customer Voice, Google Ads, Odoo, billing, or ERP writes are introduced by default.
- Odoo writes, if present, are disabled by default and explicit-feature-flagged.
- Any email/calendar behavior is approval-gated or an existing configured intake-notification behavior.
- No secrets or credentials are committed.
- No full customer data export is exposed publicly.
- Existing static pages, SEO assets, and runtime config behavior remain intact.

## Output

Return:

1. Blocking issues
2. Non-blocking issues
3. Suggested minimal patch
4. Ship / no-ship recommendation

Do not deploy, migrate customer data, create CRM records in external systems, launch paid Ads, or mutate Dynamics/Dataverse/Odoo/Google Ads from this skill.
