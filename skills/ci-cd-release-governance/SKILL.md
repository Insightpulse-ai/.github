---
name: ci-cd-release-governance
description: Use when reviewing, designing, or documenting CI/CD, build validation, artifact promotion, managed-solution delivery, Azure Pipelines posture, GitHub Actions posture, or release-governance boundaries for this repo. Triggers: "CI/CD", "pipeline", "release governance", "build artifact", "managed solution", "Azure Pipelines", "GitHub Actions", "deployment gate".
---

# CI/CD Release Governance

## Source Authority

- CI/release contract:
  - `docs/spec/odoo-azure-architecture/10-ci-cd-release-governance.md`
  - `docs/architecture/AZURE_DEVOPS_INTEGRATION.md`
- Power Platform ALM lane:
  - `docs/architecture/POWER_PLATFORM_LAYER.md`
  - `business-apps/ssot/power-platform/git-integration.yaml`
- Architecture skills profile:
  - `docs/architecture/ARCHITECTURE_SKILLS_PROFILE.md`

## Use For

- define CI, nightly, and release build roles
- review artifact promotion and approval gates
- classify GitHub Actions versus Azure Pipelines responsibilities
- document managed-solution delivery and Git-connected Power Platform flow
- document diagram regeneration as a docs/evidence artifact lane when sourced
  from reviewed structured inputs
- keep release claims tied to evidence instead of diagrams or intent

## Do Not Use For

- changing deployment authority by documentation alone
- claiming production is live because a pipeline exists
- allowing ad hoc deploys to replace governed promotion
- treating maker edits in test/prod as the ALM baseline

## Workflow

1. Classify the delivery lane.

- app or container CI
- infrastructure validation
- Power Platform solution ALM
- release evidence and approval

2. Separate build types.

- `CI build`: compile, lint, unit/static checks, fast PR feedback
- `nightly build`: heavier integration, smoke, UI, or longer suites
- `release build`: signed or governed deployable artifact with promotion evidence

3. Preserve authority split.

- GitHub PRs and CI remain engineering execution surfaces.
- Azure Pipelines and approved deploy lanes remain deploy authority where
  defined.
- Power Platform dev environments sync unmanaged solution source to Git.
- Test/prod receive managed artifacts through CI/CD or Power Platform pipelines.

4. Tie release claims to evidence.

- artifact identity
- Git SHA
- validation results
- approval outcomes
- what-if or infra validation evidence where required

5. Classify diagram automation correctly.

- CI may regenerate architecture diagrams from Bicep, Terraform, or normalized
  structured inputs.
- Generated diagrams are docs/evidence artifacts unless separately backed by
  runtime discovery evidence.
- A successful diagram pipeline does not prove the deployed environment matches
  the render.

6. Reject unsafe shortcuts.

- no prod maker edits as the delivery model
- no docs-only readiness claims
- no weakening of approval, RBAC, or gated mutation rules

## Decision Rules

- failed validation blocks downstream deployment claims
- CI/CD is delivery machinery, not runtime proof
- Dataverse Git integration is developer-environment ALM, not production truth
- managed artifacts, not editable prod state, move downstream
- diagram automation belongs in the docs/review lane unless a spec explicitly
  defines a stronger evidence contract

## Output Template

```markdown
Lane: <app|infra|power-platform|release>
Build type: <ci|nightly|release>
Source surface: <GitHub|Azure DevOps|Dataverse Git>
Deploy authority: <system>
Artifact type: <image|bundle|managed solution|spec pack>
Required evidence:
- <item>
- <item>
Blocked by:
- <gate>
```
