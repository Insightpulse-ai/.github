# Dynamics 365 F&O Agent Readiness

Validate the target Dynamics 365 Finance & Operations / Power Platform environment.

## Required outcome

Produce a minimal repo patch that updates SSOT and evidence for:

- target environment
- Dynamics 365 app state
- Dataverse solution state
- agent/copilot prerequisite state
- blockers
- next safe action

## Strict constraints

- Do not touch production unless explicitly scoped.
- Do not retry installs while state is `Installing`.
- Do not switch target environments.
- Do not mark complete without runtime evidence.
- Do not use Microsoft sample repos as runtime source of truth.

## Required files

- `docs/evidence/<timestamp>-d365-agent-readiness/README.md`
- `ssot/d365/environments.yaml`, if present
- `ssot/d365/apps.yaml`, if present
- `ssot/d365/agents.yaml`, if present

## Environment anchors

- Target environment: `ipai-d365fno-baseline-pp`
- Untouched environment: `ipai-d365fno-baseline-pp-v2`
- Invoice Capture anchor: `msdyn_FnoInvoiceCaptureAnchor`
- Interim async checkpoint: `submitted_installing`
- Interim Dataverse observation: `AutoDataCapture` only
- Full Invoice Capture solution chain not yet validated unless newer repo evidence says otherwise

## Final status enum

Use exactly one:

- `submitted_installing`
- `installed_pending_configuration`
- `validated_installed`
- `blocked_failed_install`
- `blocked_missing_solution`
- `blocked_missing_feature`
- `blocked_identity`
- `blocked_license`
