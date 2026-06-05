# InsightPulseAI — Org-wide Agent Instructions

Org-wide defaults for every `Insightpulse-ai` repository. A repo's own `AGENTS.md` /
`CLAUDE.md` / `copilot-instructions.md` may narrow or override these for its path.
Copilot-specific rules live alongside in [`copilot-instructions.md`](copilot-instructions.md).

## Workspace Control Plane Policy

The `Insightpulse-ai` multi-repo estate is organized as a **control plane + delivery units**:

- The workspace **root** (the multi-root aggregate / cross-repo surface) owns cross-repo
  strategy, exec plans, governance, architecture, templates, cross-repo specs/evidence, and
  cross-repo routing/governance skills + the ownership matrix.
- Each **repo is a self-contained delivery unit** owning its implementation, runtime, specs,
  evidence, evals, skills, and contracts.

Authoritative detail (in the `Insightpulse-ai/docs` repo):
`governance/workspace-control-plane.md`, `governance/ownership-matrix.yaml`,
`governance/root-folder-guardrails.yaml`.

### Repo ownership
- `business-apps` — Microsoft Business Apps / Power Platform / D365 F&O delivery
- `agent-platform` — agent runtime, orchestration, tool/memory/eval contracts
- `automations` — control-plane implementation: governed-delivery-system, scanners, validators,
  policy-as-code, generators, Azure-native automation glue
- `data-intelligence` — Fabric, Power BI, semantic models, lakehouse, data products
- `design` — design tokens, brand, Fluent UI, design-system assets
- `templates` — reusable scaffolds and starter templates
- `infra` — Azure IaC, AVM modules, policy, landing-zone contracts
- `marketplace-publishing` — Partner Center, AppSource packages, offer metadata, certification evidence
- `docs` — cross-repo architecture, ADRs, governance, decision records
- `odoo` — Odoo extension/localization/edge-workflow runtime (D365 F&O remains transactional SoR)

### Hard rules
- A repo cannot own another repo's product/runtime implementation.
- Cross-repo moves happen via repo-local PRs — never by moving files across repo boundaries
  from an aggregate root.
- Do not auto-deprecate a folder that carries an active README/spec; reclassify it in
  `ownership-matrix.yaml` first.
- Root / cross-repo `.codex` skills = routers / governance / source-intake / evidence-review only.

## Authority model (estate-wide)
- Dynamics 365 Finance & Operations is the transactional system of record.
- Dataverse / Power Platform is the app, solution, evidence, and agent integration surface.
- Azure DevOps / GitHub are the planning, source, PR, and evidence authorities.
- Microsoft public repositories and docs are reference/donor patterns only.

## ISV delivery doctrine (thin overlay)
- Ship the **smallest owned managed solution** that wraps native Microsoft capabilities and
  donor templates. Do not publish a broad product suite first.
- D365 F&O stays the SoR; Dataverse stores workflow/config/evidence only; Power Automate gates
  write-like actions; ERP writes are approval-gated. No X++ extension in a first release.

## Non-negotiables
- Secrets live in Key Vault / GitHub Actions secrets / env — never hardcoded or logged.
- OAuth/OIDC-first; managed identity / federated credentials before static secrets.
- No Default Solution delivery; no ungoverned Dataverse/D365 F&O mutation.
