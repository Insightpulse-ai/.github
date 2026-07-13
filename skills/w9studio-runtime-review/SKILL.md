---
name: w9studio-runtime-review
description: Review W9 Studio landing app runtime changes for route compatibility, config injection, SEO assets, and Azure Container Apps safety.
---

Use this skill for changes under `web/apps/w9studio-landing`.

Check:

- Node server still listens on port `3000`.
- `entrypoint.sh` still generates `/config.js`.
- `/api/chat` remains available.
- `/api/waitlist-signup` remains the current waitlist API.
- `/api/booking-inquiry` remains a compatibility alias.
- Static SEO pages, sitemap files, verification files, `llms.txt`, robots files, and `w9-nap.json` are preserved.
- Runtime assumptions are not moved from Azure Container Apps to Google Cloud.

Return:

1. Blocking issues
2. Non-blocking issues
3. Minimal patch recommendation
4. Verification commands
