---
applyTo: "programs/agent-platform/foundry/**,docs/runbooks/foundry-agent-inventory.md"
---

# Foundry Agent Governance Instructions

Microsoft Foundry is the agent, evaluation, and orchestration layer.

Rules:

- Prompt agents are preferred for managed review/eval assistants.
- Hosted agents require explicit runtime, identity, observability, and cost review.
- No agent may mutate production systems without approval gates.
- No agent may write to ERP, Odoo, D365, Dataverse, or Power Platform admin surfaces without documented approval.
- Every agent must have owner, domain, purpose, type, version, tool list, data boundary, eval status, and promotion status.
- Duplicate/legacy agents must be marked canonical, alias, deprecated, or retired.
- Published agents require eval evidence and rollback plan.
