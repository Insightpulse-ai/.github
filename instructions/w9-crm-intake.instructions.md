---
applyTo: "web/apps/w9studio-landing/**,docs/runbooks/w9-crm-*.md,programs/crm/w9studio/**"
---

# W9 CRM Intake Instructions

W9 CRM work must be phased.

## Current Phase

Phase 1 is lightweight CRM intake inside the existing W9 app/API.

## Rules

- Preserve `/api/waitlist-signup`.
- Preserve `/api/booking-inquiry` as compatibility alias.
- Normalize waitlist and booking inquiries into a lead intake record.
- Default lead status is `new`.
- Allowed statuses are `new`, `qualified`, `quoted`, `scheduled`, `won`, and `lost`.
- Capture source, referrer, UTM fields, and click IDs when available.
- Do not introduce Dynamics 365, Dataverse, Customer Insights, Customer Voice, Odoo, or Google Ads write dependencies in Phase 1.
- Do not send emails or create calendar events without approval gates.
- Do not collect unnecessary sensitive data.
- Do not expose internal lead lists publicly.
- Keep Azure Container Apps as the current W9 production runtime.
