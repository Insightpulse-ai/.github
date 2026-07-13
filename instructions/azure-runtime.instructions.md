---
applyTo: "web/apps/w9studio-landing/**,infra/**,.github/workflows/**"
---

# Azure Runtime Instructions

## Current W9 Runtime

- Production host: `https://www.w9studio.net/`
- Azure Container App: `ipai-w9studio`
- Resource group: `rg-ipai-dev-odoo-sea`
- Target port: `3000`
- Container registry/image family: `acripaiodoo.azurecr.io/w9studio-landing`

## Rules

- Do not deploy, update ACA traffic, create revisions, or mutate Azure runtime unless the user explicitly asks for deployment.
- For deployment work, verify image architecture, revision health, traffic weight, and live HTTP evidence before claiming success.
- Preserve runtime config injection through `entrypoint.sh`.
- Do not weaken Azure, GitHub Actions, RBAC, secrets, or release gates.
