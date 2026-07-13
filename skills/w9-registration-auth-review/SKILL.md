---
name: w9-registration-auth-review
description: Review Studio W9 registration/auth changes for verified intake gating and public-site access preservation.
---

Use this skill when reviewing registration or auth changes for `web/apps/w9studio-landing`.

## Source Files

Review these first:

- `web/apps/w9studio-landing/server.js`
- `web/apps/w9studio-landing/index.html`
- `web/apps/w9studio-landing/entrypoint.sh`
- `web/apps/w9studio-landing/docs/crm-intake.md`
- `docs/runbooks/w9-registration-auth-policy.md`
- `docs/runbooks/w9-social-account-verification.md`

## Checks

- Public marketing pages remain browseable without login.
- `/api/chat` remains public.
- `GET /api/me` returns signed-out state when anonymous.
- Anonymous `POST /api/waitlist-signup` returns `401 auth_required`.
- Anonymous `POST /api/booking-inquiry` returns `401 auth_required`.
- Verified authenticated intake is accepted.
- Unverified email is rejected.
- Server trusts only Azure Container Apps auth headers.
- Browser-submitted `registrant`, `auth_provider`, `provider_subject`, `email_verified`, and `crm.status` are ignored.
- Public response contains only a small `leadIntake` summary.
- Raw claims, principal ID, provider subject, tokens, internal notes, and secrets are not returned.
- No Dynamics, Dataverse, Odoo, Google Ads, Customer Voice, calendar hold, payment, or admin export behavior is added.

## Output

Return:

1. Blocking issues
2. Non-blocking issues
3. Minimal patch recommendation
4. Ship / no-ship recommendation
