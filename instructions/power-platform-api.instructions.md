---
applyTo: "docs/runbooks/power-platform-api-inventory.md"
---

# Power Platform API Instructions

This runbook is the canonical inventory and guardrail document for Power Platform API usage.

Rules:

- Default posture is read-only.
- `GET` inventory/reporting calls are allowed for documentation and evidence planning.
- `POST`, `PATCH`, `PUT`, and `DELETE` require explicit approval gates.
- Environment-level calls must include a target environment ID.
- Tenant-level calls infer tenant from the OAuth bearer token.
- Do not introduce production mutation from Copilot, Foundry, MCP, or CI without approval evidence.
- Do not commit tokens, client secrets, tenant secrets, or service principal credentials.
- Treat `licensing` and `appmanagement` as current known namespaces, not full API coverage.
