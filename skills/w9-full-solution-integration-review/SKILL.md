---
name: w9-full-solution-integration-review
description: Review W9 Studio Microsoft-native CRM, Dynamics 365, Power Platform, Customer Voice, Customer Insights, Power Automate, Copilot Studio, and Azure integration designs for phase-boundary violations, unsafe write paths, missing ALM/governance evidence, and conflicts with W9 CRM intake runbooks. Use for docs, plans, PRs, or code touching W9 full solution integration.
---

# W9 Full Solution Integration Review

Review from a release-risk stance. Findings come first and focus on unsafe
production side effects, phase-boundary drift, missing evidence, and business
process gaps.

## Source Files

Start with:

- `docs/runbooks/w9-full-solution-integration.md`
- `docs/runbooks/w9-registration-auth-policy.md`
- `docs/runbooks/w9-social-account-verification.md`
- `docs/runbooks/w9-crm-intake-data-contract.md`
- `docs/runbooks/w9-dataverse-dynamics-integration-plan.md`
- `docs/runbooks/w9-customer-voice-feedback-loop.md`
- `docs/runbooks/w9-integration-patterns.md`
- `docs/runbooks/w9-solution-alm-governance.md`
- `docs/runbooks/w9-go-live-readiness.md`
- `programs/crm/w9studio/*.md`
- `programs/business-processes/w9studio/*.md`

## Review Gates

Flag as a finding if a change:

- enables Dataverse, Dynamics, Odoo, ERP, Customer Voice, Google Ads, payment,
  billing, or calendar writes without explicit approval evidence
- claims booking confirmation without schedule validation and commercial
  confirmation
- treats Customer Voice as Phase 1 intake
- uses Microsoft Forms connector for Customer Voice automation
- deploys through Default Solution
- fabricates environment IDs, tenant IDs, publisher prefixes, solution names, or
  connection references
- trusts client-submitted identity, `email_verified`, CRM status, owner, or
  internal workflow fields
- lacks idempotency, retry, dead-letter, monitoring, or alerting for async
  integration
- collapses inquiry, qualification, quote, schedule, payment, and booking
  confirmation into one ungated automation step

## Expected Output

Use this shape:

```text
Findings:
- [severity] file:line - issue and impact

Open questions:
- ...

Validation:
- ...

Residual risk:
- ...
```

If there are no findings, say so and list remaining evidence gaps.
