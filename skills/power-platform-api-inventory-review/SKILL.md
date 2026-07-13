---
name: power-platform-api-inventory-review
description: Review the canonical Power Platform API inventory runbook for read-only discovery posture, namespace accuracy, and mutation guardrails.
---

Use this skill when reviewing `docs/runbooks/power-platform-api-inventory.md` or derived Power Platform API policy docs.

Check:

- The runbook remains canonical for API inventory and evidence.
- `licensing` and `appmanagement` are labeled as current known namespaces, not exhaustive coverage.
- `GET` discovery/evidence is separated from `POST`, `PATCH`, `PUT`, and `DELETE` mutation.
- Production mutation requires tenant, environment ID, work item, PR/commit, approval, preflight where supported, and post-action validation evidence.
- No tokens, client secrets, service principal credentials, or sensitive tenant/customer identifiers are committed.

Return:

1. Blocking issues
2. Non-blocking issues
3. Suggested minimal patch
4. Read-only/governed-write recommendation
