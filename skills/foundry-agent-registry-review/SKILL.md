---
name: foundry-agent-registry-review
description: Review Microsoft Foundry agent inventory, registry, RBAC, promotion evidence, and duplicate/legacy agent classification.
---

Use this skill when reviewing:

- `docs/runbooks/foundry-agent-inventory.md`
- `programs/agent-platform/foundry/agent-registry.md`
- `programs/agent-platform/foundry/foundry-governance.md`

Check:

- All observed agents are recorded.
- Prompt vs hosted type is explicit.
- `prisma-search-dev` remains isolated as hosted research/evidence infrastructure.
- `w9-booking-assistant-dev` remains dev-only until eval and route-contract evidence exists.
- Duplicate Pulser agents are marked canonical, alias, deprecated, or retired.
- `setup-agent` is classified or marked for retirement.
- Foundry RBAC follows least privilege: Agent Consumer, User, Project Manager, Account Owner/Owner only where justified.
- No agent is granted production mutation authority without approval gates.

Return:

1. Blocking issues
2. Non-blocking issues
3. Registry patch recommendation
4. Promotion/no-promotion recommendation
