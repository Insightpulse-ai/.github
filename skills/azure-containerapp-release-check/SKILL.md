---
name: azure-containerapp-release-check
description: Check Azure Container Apps deployment safety for W9 Studio, including image architecture, revision health, traffic, and live HTTP evidence.
---

Use this skill only when the task explicitly involves W9 Studio Azure Container Apps deployment or release validation.

Check:

- Deployment was explicitly requested.
- Image tag and digest are known.
- Image architecture is compatible with Azure Container Apps, normally `linux/amd64`.
- Container app is `ipai-w9studio`.
- Resource group is `rg-ipai-dev-odoo-sea`.
- Target port remains `3000`.
- Latest revision is `Healthy` and `Running`.
- Traffic is routed as intended.
- Live `https://www.w9studio.net/` readback proves the expected content.

Return:

1. Deployment status
2. Evidence commands and outputs to capture
3. Release risks
4. Rollback command or note
