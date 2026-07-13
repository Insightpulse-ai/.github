---
applyTo: "web/apps/w9studio-landing/**,docs/runbooks/w9-registration-*.md,docs/runbooks/w9-social-account-verification.md"
---

# W9 Registration Auth Instructions

Studio W9 registration work must keep the public marketing site browseable and require verified registration only for intake submission.

## Rules

- Keep public pages unauthenticated.
- Keep `/api/chat` public for W9 knowledge answers.
- Require verified registration for `POST /api/waitlist-signup`.
- Require verified registration for `POST /api/booking-inquiry`.
- Use Azure Container Apps auth headers as the server-trusted identity source.
- Never trust identity, provider, verified email, or CRM status from request body.
- Force public intake status to `new`.
- Return only a small public lead-intake summary.
- Do not return raw claims, provider subject, principal ID, internal notes, tokens, or secrets.
- Do not add password database, password reset, public admin export, calendar hold, payment flow, Dynamics write, Dataverse write, Odoo write by default, Google Ads conversion upload, or Customer Voice trigger.
