---
applyTo: "docs/runbooks/w9-*.md,programs/crm/w9studio/**/*.md,programs/business-processes/w9studio/**/*.md,web/apps/w9studio-landing/**/*"
---

# W9 Full Solution Integration Instructions

Use these instructions for W9 Studio Microsoft-native CRM, Power Platform,
Dynamics 365, Customer Voice, Customer Insights, Power Automate, Copilot Studio,
and Azure integration work.

## Required Posture

- Phase 1 remains lightweight app-local CRM intake.
- Public pages remain browseable.
- Waitlist and booking inquiry submission require verified registration once
  production auth is configured.
- Server-owned identity comes only from trusted platform auth headers.
- Client-submitted identity, auth provider, `email_verified`, CRM status, owner,
  internal notes, and workflow fields are ignored.
- Dataverse, Dynamics 365 Sales, Customer Voice, Customer Insights, Odoo, ERP,
  Google Ads, billing, payment, and calendar writes are disabled by default.
- Any write-capable action requires explicit approval and evidence.

## Architecture Doctrine

- Microsoft-native first.
- Reuse before custom.
- Named Power Platform solutions only; never use Default Solution for delivery.
- Dataverse is workflow/evidence/config/app state.
- Dynamics 365 Sales is future lead/opportunity system.
- Power Automate is approval-gated workflow.
- Copilot Studio is the Microsoft-native agent layer.
- Azure remains current W9 runtime authority.
- Azure AI Foundry evaluates/orchestrates and is not a system of record.
- MCP write paths require a proven native gap and governance approval.

## Review Checklist

- Phase boundary is explicit.
- System-of-record owner is named for each data object.
- Integration category is identified: UI, data, or process.
- Async integrations include idempotency, retry, dead-letter, monitoring, and
  alerting.
- Customer Voice is post-shoot Phase 3 only and does not use Microsoft Forms
  connector.
- Google Ads offline conversion and paid media writeback remain Phase 4+ and
  approval-gated.
- No fabricated tenant IDs, environment IDs, publisher prefixes, solution names,
  connection names, credentials, billing IDs, or provider claims.
- No production deployment or tenant mutation is implied by docs-only changes.
