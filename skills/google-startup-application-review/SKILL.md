---
name: google-startup-application-review
description: Review Google for Startups Cloud Program and ISV Startup Springboard materials for W9 Studio / InsightPulseAI consistency.
---

Use this skill when reviewing Google startup-program documents under `programs/google-startups/w9studio`.

Check:

- Applicant entity is W9 Studio.
- Business email is `business@w9studio.net`.
- Website domain is `w9studio.net`, not a full URL.
- Product/platform is InsightPulseAI.
- Funding stage is not overstated.
- Billing IDs are redacted in repo files.
- Google Cloud is positioned as AI lab / credits / Marketplace readiness, not as immediate production migration.
- Google Workspace is documented as optional evaluation only.
- Workspace is not described as the startup credits application.
- Do not recommend contacting Workspace sales before Google for Startups Cloud Program outcome.
- Do not recommend starting paid Workspace if preserving possible Workspace startup benefit eligibility.
- Confirm business identity alignment:
  - business email: `business@w9studio.net`
  - startup domain: `w9studio.net`
  - billing admin domain: `@w9studio.net`
- Confirm no full Google Cloud Billing Account ID is committed.
- W9 Studio is positioned as an AI-native SaaS/product company, not an agency/dev shop.

Return:

1. Blocking issues
2. Non-blocking issues
3. Suggested minimal patch
4. Submit/no-submit recommendation
