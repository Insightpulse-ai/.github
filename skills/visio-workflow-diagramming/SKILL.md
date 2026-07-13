---
name: visio-workflow-diagramming
description: Use when planning, reviewing, or documenting workflow, BPMN, approval, Power Automate, or integration-process diagrams where Visio is an authoring or export surface but not the repo source of truth. Triggers: "Visio", "workflow diagram", "BPMN", "Power Automate flow map", "approval flow", "process diagram".
---

# Visio Workflow Diagramming

## Source Authority

- Diagram doctrine:
  - `docs/architecture/ARCHITECTURE_DIAGRAM_DOCTRINE.md`
- Integration and workflow context:
  - `docs/architecture/PULSER_ERP_INTEGRATION_OVERVIEW.md`
  - `docs/architecture/POWER_PLATFORM_LAYER.md`
- CI/release context for solution-backed flows:
  - `docs/spec/odoo-azure-architecture/10-ci-cd-release-governance.md`

## Use For

- model business workflows, BPMN, approvals, and operator procedures
- map Power Automate or Dataverse solution workflows at the process level
- produce stakeholder-facing workflow visuals and export artifacts
- separate workflow design from platform topology design

## Do Not Use For

- canonical Azure architecture topology
- generated Azure runtime inventory
- treating `.vsdx` as the only source of record
- claiming a Power Automate or Planner runtime exists without implementation

## Required Context

Collect these before producing workflow guidance:

- workflow purpose and owning business process
- whether the flow is advisory, approval-gated, or mutation-capable
- whether the implementation target is Power Automate, Pulser, or manual ops
- where the reviewed Markdown/runbook record will live

## Workflow

1. Classify the artifact.

- Workflow / BPMN / approval path: Visio is allowed.
- Platform topology: use `draw.io` instead.
- Generated Azure topology: use the generated topology bundle path instead.

2. Preserve the boundary.

- Keep the reviewed Markdown or runbook in-repo.
- If a `.vsdx` exists, treat it as an authoring or export surface only.
- For Dataverse-backed flows and apps, keep source control in Dataverse Git
  integration, not in Visio.

3. Describe the process in execution terms.

- actors
- systems
- triggers
- approvals
- blocked branches
- evidence outputs

4. Mark mutation posture clearly.

- read-only discovery
- draft-producing
- approval-gated mutation
- blocked / admin-only

5. Keep implementation claims conservative.

- planned workflow != shipped workflow
- designed export path != deployed automation

## Decision Rules

- Visio is allowed for workflow design and rendering, not as architecture truth.
- Commit exported review artifacts plus companion Markdown when the workflow is
  important to repo history.
- Do not use Visio to bypass Power Platform ALM, Dataverse Git integration, or
  repo-owned architecture docs.

## Output Template

```markdown
Artifact type: workflow
Authoring posture: Visio allowed, export-only truth
Owning process: <name>
Runtime target: <Power Automate|Pulser|manual ops|mixed>
Mutation class: <read-only|draft|approval-gated|blocked>
Repo authority record: <markdown/runbook path>
```
