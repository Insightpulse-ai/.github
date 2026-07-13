# Copilot Instructions Base Standard

Follow the active repository's `AGENTS.md` first. This file is a base standard
for repo-local `.github/copilot-instructions.md`; it is not a replacement for
repo-local authority.

## Required Behavior

- Inspect repo-local instructions before editing.
- Keep PRs focused.
- Prefer validators, tests, and runtime readback over narrative claims.
- Do not create or expose secrets.
- Do not bypass release, security, RBAC, or approval gates.
- Do not directly mutate production systems.

## Required Routing

If the task belongs to another repository, stop and route it to that owner
instead of creating cross-owner implementation files.

Common owners:

- `business-apps`: D365 F&O, Dataverse, Power Platform, managed solutions, and
  business-app release evidence.
- `marketplace-publishing`: AppSource, Partner Center, offers, commercial gates,
  legal/support pages, and submission evidence.
- `agent-platform`: Foundry, hosted agents, tool contracts, evals, traces, and
  orchestration.
- `automations`: scanners, validators, generators, and policy-as-code.
- `infra`: Azure IaC and policy.
- `odoo`: Odoo runtime and addons.

## Required Evidence

Every PR must list:

- source of truth consulted
- files changed
- tests or validators run
- gates passed
- gates failed
- release-readiness impact
- rollback or no-production-mutation note
