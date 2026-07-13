# D365 F&O Feature Flag Readback

Use GitHub Copilot cloud agent to continue the committed readiness sweep.

## Context

- Current evidence path: `docs/evidence/20260517-d365-agent-readiness/`
- Current SSOT files:
  - `ssot/d365/environments.yaml`
  - `ssot/d365/agents.yaml`
  - `ssot/power-platform/apps.yaml`
- `ipai-d365fno-baseline-pp` is the best current deployment target.
- 10 of 35 agent cells are `gate=ready`.
- 25 of 35 cells are `blocked_missing_solution`.
- `gate=ready` does not mean `gate=validated`.

## Objective

Perform read-only F&O feature-flag readback for the 10 `gate=ready` cells.

## Rules

- Do not mutate F&O, Dataverse, PPAC, Entra, or Azure.
- Do not install missing packages.
- Do not provision new environments.
- Do not switch the target environment to chase installed anchors.
- Do not promote any cell to `validated` unless all required evidence exists.
- Preserve API pagination for all list/readback operations.

## Required output

- Minimal patch/diff only.
- Timestamped raw evidence under `docs/evidence/20260517-d365-agent-readiness/`.
- Updated readiness summary.
- Explicit classification for every ready cell:
  - `ready_feature_flags_confirmed`
  - `blocked_missing_feature`
  - `blocked_feature_readback_unavailable`

## Next step after this prompt

After feature flags are read, proceed only to connection-reference readback and bot record state readback.
