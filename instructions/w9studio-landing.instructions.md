---
applyTo: "web/apps/w9studio-landing/**"
---

# W9 Studio Landing Instructions

This app is the production W9 Studio landing site.

## Runtime

- Node server listens on port `3000`.
- `entrypoint.sh` generates `/config.js` at container start.
- `/api/chat` is the assistant route.
- `/api/waitlist-signup` is the current waitlist API.
- `/api/booking-inquiry` is a legacy compatibility alias.

## Guardrails

- Preserve route compatibility for `/`, `/studio-rates`, `/studio-location`, `/faq`, `/api/chat`, `/api/waitlist-signup`, and `/api/booking-inquiry`.
- Do not break SEO static pages.
- Do not remove crawler assets, verification files, sitemap files, or NAP JSON.
- Do not introduce frontend-only environment assumptions; runtime config is injected through `entrypoint.sh`.
- Do not replace Azure Foundry with Gemini directly; add provider abstraction first if needed.
- Keep Azure Container Apps as production runtime unless explicitly approved.
