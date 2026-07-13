---
name: drawio-architecture-authoring
description: Use when creating, updating, reviewing, or exporting repo-owned draw.io architecture diagrams for Azure, Pulser, Odoo, landing zones, CI/CD topology, or platform boundary views. Triggers: "draw.io", "drawio", "architecture diagram", "landing zone diagram", "target-state diagram", "Azure diagram".
---

# draw.io Architecture Authoring

## Source Authority

- Diagram doctrine:
  - `docs/architecture/ARCHITECTURE_DIAGRAM_DOCTRINE.md`
  - `docs/spec/odoo-azure-architecture/92-architecture-diagram-system.md`
  - `docs/spec/odoo-azure-architecture/94-azure-diagram-levels-and-views.md`
- Current reviewed diagram set:
  - `docs/architecture/diagrams/`
- Related architecture profile:
  - `docs/architecture/ARCHITECTURE_SKILLS_PROFILE.md`
- Pattern source for draw.io MCP composition defaults:
  - `https://thomasthornton.cloud/azure-diagram-agent-skill-with-draw-io-mcp/`

## Use For

- maintain reviewed target-state architecture diagrams in `.drawio`
- choose the right diagram level: `overview`, `high`, or `low`
- keep Azure, Odoo, Pulser, MCP, and CI/CD boundaries visually consistent
- render reviewed diagrams from structured architecture inputs when the source
  contract is already approved
- export reviewed diagrams to `svg`, `png`, or `pdf`
- compare a diagram to spec, SSOT, or architecture doctrine

## Do Not Use For

- generated as-built Azure topology snapshots
- Visio workflow or BPMN authoring
- diagram-only architecture changes with no supporting spec or SSOT update
- claiming a runtime is live because a diagram exists

## Required Context

Collect these before editing a diagram:

- target view name or owning doc
- whether the task is `target-state`, `as-built`, or `workflow`
- the authority source that the diagram must reflect
- expected output format: `.drawio` only or `.drawio` plus exports

## Workflow

1. Classify the diagram.

- If it defines target-state architecture, stay in `draw.io`.
- If it is runtime inventory, route to the generated topology path instead.
- If it is workflow/BPMN, route to the Visio workflow skill instead.

2. Load the governing source before editing.

- Read the owning architecture or spec doc first.
- Treat `.drawio` as the editable visualization layer only.
- Preserve excluded paths and authority boundaries visibly where required.

3. Choose the right detail level.

- `overview`: context and platform ownership
- `high`: services, subscriptions, VNets, landing zones, control planes
- `low`: CI/CD, approval-gates, read/write boundaries, blocked flows

4. Start from structured architecture inputs.

- Prefer approved spec, SSOT, IaC summaries, or normalized topology inputs over
  hand-typed canvas-only invention.
- Treat the diagram as a derived communication surface.
- If the source is weak or contradictory, fix the source or label the gap
  instead of inventing missing architecture.

5. Apply draw.io conventions.

- Use Azure shapes for Azure services.
- Use containers for subscriptions, VNets, landing zones, and trust boundaries.
- Keep labels explicit about ownership and authority.
- Prefer multiple focused diagrams over one overloaded canvas.
- Prefer left-to-right primary flow.
- Keep to `3` to `4` major zones or lanes when one board is sufficient.
- Use short stage labels instead of verbose paragraphs on the canvas.
- Use one icon per major service boundary unless repetition is materially
  clearer.
- Minimize crossing connectors.
- Check icon availability before finalizing the board.

6. Export only after the source is coherent.

- Keep `.drawio` as the editable master.
- Export `svg/png/pdf` as derived review artifacts when needed.

## Decision Rules

- `draw.io` is the canonical editable format for maintained architecture
  diagrams in this repo.
- Spec, SSOT, and IaC remain architecture authority.
- Use `draw.io` for target-state topology, not generated runtime evidence.
- Structured-input generation improves repeatability but does not upgrade a
  diagram into deployment proof.
- Do not imply dependency flow unless the relationships are backed by evidence.
- Do not let reference-pattern diagrams drift into deployment claims.

## Output Template

```markdown
Diagram type: target-state
Owning authority: <spec/architecture doc>
Primary source file: <drawio path>
Changed view: <overview|high|low>
Exports updated: <none|svg|png|pdf>
Boundary notes:
- <boundary>
- <boundary>
```
