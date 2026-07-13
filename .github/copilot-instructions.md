# GitHub Copilot Instructions - InsightPulseAI Organization

Follow the active repository's `AGENTS.md` first. This file is an organization
bridge for the `.github` control repository and shared defaults; it is not a
replacement for repo-local instructions.

## Real Organization Structure

- The workspace parent `Insightpulse-ai/` is a multi-root control plane.
- Nested repositories own implementation and release evidence.
- Use `docs/governance/ownership-matrix.yaml` to route ambiguous work.
- Do not create product runtime code or release evidence at the workspace parent
  when an owning nested repo exists.

## Repository Routing

- `.github`: organization GitHub standards, templates, reusable workflows, and
  Copilot/GitHub governance.
- `docs`: cross-repo strategy, architecture, governance, exec plans, and evidence
  rollups.
- `automations`: scanners, validators, generators, policy-as-code, and governed
  delivery system.
- `business-apps`: D365 F&O, Dataverse, Power Platform, Copilot business apps,
  managed solutions, and business-app release evidence.
- `agent-platform`: agent runtime, hosted agents, tool contracts, memory
  contracts, orchestration, and evals.
- `infra`: Azure IaC, AVM/Bicep modules, landing zone contracts, and Azure policy.
- `marketplace-publishing`: Partner Center, AppSource, offer metadata,
  certification, and publish evidence.
- `odoo`: Odoo runtime/addons for the Odoo product lane only.

## Universal Rules

- Inspect the owning repo's `AGENTS.md`, `CLAUDE.md`, specs, and SSOT files
  before editing.
- Keep changes scoped to the owner repo and task.
- Do not vendor upstream accelerators or reference repos without provenance,
  license, security, and branding review.
- Do not add secrets, tokens, tenant IDs, or credentials.
- Do not weaken workflows, branch protection, RBAC, or policy gates.
- Do not claim readiness from repository intent alone; use validators, runtime
  readback, or release evidence.

## Mutation Boundaries

Copilot may propose, patch, test, and open pull requests. Copilot must not:

- deploy Azure resources or production applications
- submit or publish Partner Center offers
- change pricing, billing, payouts, private offers, subscriptions, or metering
- import managed solutions into production
- mutate D365 F&O, Dataverse, Odoo, or customer production data
- approve releases or close Azure Boards work without child-rollup evidence

## Business Apps Reminder

When working in `business-apps`, follow `business-apps/AGENTS.md` and the
path-scoped instructions under `business-apps/.github/instructions/`. D365 F&O
is the ERP system of record; Dataverse stores workflow, evidence, configuration,
and app state; Power Platform solutions are the deployable ALM unit; no Default
Solution delivery is allowed.

## W9 Studio / Google Startup / MediaOps Layer

- Azure is the current production runtime authority for W9 Studio.
- W9 Studio landing app path: `web/apps/w9studio-landing`.
- W9 Studio public host: `https://www.w9studio.net/`.
- W9 Studio Azure Container App: `ipai-w9studio`.
- W9 Studio resource group: `rg-ipai-dev-odoo-sea`.
- W9 Studio target port: `3000`.
- Google Cloud is a startup-credit, AI lab, Gemini/Gemma experiment, and Marketplace-readiness environment unless explicitly approved otherwise.
- Do not move the live W9 Studio Azure Container Apps runtime to Google Cloud as part of Google startup-credit work.
- Do not commit full Google Cloud Billing Account IDs, provider keys, ACS keys, Odoo credentials, Azure tokens, Google credentials, private keys, customer data, or billing screenshots containing sensitive data.
- UGC MediaOps is an OSS adjunct pattern library for creative/media finishing workflows; canonical repo: `https://github.com/Insightpulseai/ugc-mediaops-kit`. It does not own ERP workflows, production source-of-record writes, Azure production deployment, or startup-credit evidence.
- Awesome Copilot assets may be used as reviewed pattern references only. Do not bulk vendor the `github/awesome-copilot` repository or install unreviewed agents, skills, hooks, workflows, or plugins.
