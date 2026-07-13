---
name: integration-architecture-boundary
description: Use when defining or reviewing system boundaries, integration posture, source-of-record ownership, runtime authority, tool mediation, or ERP-to-Microsoft interaction patterns across Odoo, Azure, Power Platform, MCP, Foundry, and agents. Triggers: "integration architecture", "system boundary", "source of record", "runtime authority", "Dataverse boundary", "MCP boundary", "ERP integration".
---

# Integration Architecture Boundary

## Source Authority

- Core architecture:
  - `docs/architecture/PULSER_ERP_INTEGRATION_OVERVIEW.md`
  - `docs/architecture/PULSER_COMBINED_TARGET_ARCHITECTURE.md`
  - `docs/architecture/POWER_PLATFORM_LAYER.md`
- Diagram and architecture posture:
  - `docs/architecture/ARCHITECTURE_DIAGRAM_DOCTRINE.md`
  - `docs/architecture/ARCHITECTURE_SKILLS_PROFILE.md`
- Boundary specs:
  - `docs/spec/odoo-azure-architecture/00-architecture-overview.md`
  - `docs/spec/odoo-azure-architecture/101-agentic-layer-contract.md`
  - `docs/spec/odoo-azure-architecture/103-copilot-studio-action-broker-boundary.md`
  - `docs/spec/odoo-azure-architecture/115-mcp-foundry-boundary.md`

## Use For

- define ownership between Odoo, Azure, Power Platform, MCP, and agents
- separate target-state architecture from deployed runtime evidence
- review read/write boundaries and approval-gated mutation posture
- classify an integration as benchmark-only, planned, implemented, or live
- map the correct control plane for a capability

## Do Not Use For

- direct ERP mutation design that bypasses approval rules
- turning SharePoint, Visio, or App Advisor into architecture authority
- treating guidance surfaces as execution or deploy authority
- collapsing source-of-record and workflow surfaces into one plane

## Workflow

1. Classify each plane first.

- `Odoo`: transactional source of record
- `Azure`: runtime authority
- `Power Platform`: workflow/admin/solution ALM lane
- `MCP`: governed tool boundary
- `Agent Platform / Foundry`: policy, eval, routing, orchestration
- `draw.io / Visio / Mermaid`: visualization surfaces only

2. Classify the integration posture.

- `reference pattern`
- `benchmark-only`
- `planned`
- `implemented local`
- `live and evidenced`

3. Check mutation posture.

- read-only
- draft-producing
- approval-gated mutation
- admin-only blocked surface

4. Keep ALM and runtime separate.

- Git integration and CI/CD describe delivery machinery.
- Azure inventory and runtime evidence describe deployed shape.
- Diagrams describe reviewed intent or derived views.

5. Constrain visual claims.

- A left-to-right stage board is a communication aid, not automatic dependency
  authority.
- Relationship arrows must be backed by source evidence or clearly treated as
  conceptual flow only.
- Evidence boards may organize observations visually without claiming end-to-end
  runtime coupling.

6. Produce a boundary-first result.

- owner
- authority
- tool surface
- evidence path
- non-goals

## Decision Rules

- Odoo remains source of record unless an explicit spec says otherwise.
- Azure remains runtime authority.
- Power Platform Git integration is ALM/source-control for Dataverse-backed
  solution assets only.
- SharePoint and OneDrive are artifact/discovery surfaces, not workspace truth.
- App Advisor is guidance-only.
- Visio is an authoring or export surface, not topology truth.
- Diagram style references can improve readability without changing architecture
  authority.

## Output Template

```markdown
Capability: <name>
Status: <reference|benchmark|planned|implemented|live-evidenced>
System of record: <system>
Runtime authority: <system>
Workflow/admin plane: <system>
Governed tool boundary: <system>
Mutation posture: <read-only|draft|approval-gated|blocked>
Evidence path:
- <doc or artifact>
Non-goals:
- <item>
```
