# GitHub Copilot Instructions — IPAI canonical

> Authority: this file mirrors the doctrine in `CLAUDE.md` for the GitHub Copilot Coding Agent.
> Do NOT diverge from CLAUDE.md without an ADR.
> Path-scoped extensions live in `.github/instructions/<scope>.instructions.md` (mirrors `.claude/rules/*.md` (per CLAUDE.md doctrine)).
> Source: `Insightpulse-ai/docs/governance/COPILOT_AGENTIC_SDLC_ADOPTION.md`.

## Architecture lock (do not violate)

- **Odoo CE 18.0 + OCA + thin `ipai_*` delta** — Odoo is system of record (per Rule 31 lane model)
- **Pulser for Odoo** — governed in-ERP assistant, NOT generic chatbot (per `docs/spec/pulser-odoo/constitution.md`)
- **Microsoft Fabric is PRIMARY analytics + serving plane** (Rule 13)
- **Power BI is PRIMARY consumption surface** (Rule 11)
- **Databricks is OPTIONAL EXTENSION lane** only when activation criteria met (`platform/ssot/air/fabric_databricks_activation.yaml`)
- **MAF runtime + AGT middleware mandatory for agents** (Rule 10a + Rule 30)
- **Foundry default provider; Foundry Local for Solo mode** (Rule 25 L4)
- **Azure-native only** — Supabase / n8n / Cloudflare / Vercel / DigitalOcean all DEPRECATED (CLAUDE.md deprecation table)
- **GitHub Actions = CI + nonprod deploy via OIDC** (Engineering & Delivery Authority REVISED 2026-04-19)
- **Azure Pipelines = production deploy authority** (per `ssot/governance/platform-authority-split.yaml`)

## Doctrine cross-references (READ before generating significant work)

- `CLAUDE.md` (root) — primary doctrine
- `docs/spec/data-intelligence-foundation/` — AIR spec bundle (when `data-intelligence` work)
- `docs/spec/pulser-odoo/` — Pulser product spec (when Pulser work)
- `docs/governance/RELEASE_GATES.md` — G0-G4 release gates
- `docs/governance/COPILOT_GATES.md` — C1-C7 copilot gates
- `docs/governance/SAAS_MULTITENANCY_GATES.md` — T1-T8 multitenancy gates
- `docs/governance/POLICY_LIFECYCLE.md` — policy authoring rules
- `docs/governance/RACI.md` — approval authority
- `docs/governance/AZURE_DECISION_PRINCIPLES.md` — WAF gates per decision
- `docs/architecture/AIR_TARGET_STATE.md` — AIR canonical baseline
- `docs/architecture/FABRIC_DATABRICKS_BOUNDARY.md` — lane boundary
- `docs/architecture/CENTRAL_AI_GATEWAY.md` — north-south AI access plane
- `docs/architecture/NETWORK_SECURITY_TOPOLOGY.md` — security baseline + Defender gap
- `platform/ssot/air/*.yaml` — machine-readable SSOT (consult before editing data contracts)
- `platform/registry/accelerators/**/*.yaml` — accelerator adoption decisions

## Forbidden patterns (auto-reject)

| Pattern | Why | Replace with |
|---|---|---|
| Hardcoded secrets / connection strings | CLAUDE.md secrets policy | Azure Key Vault + Managed Identity |
| Direct Vercel deployment | Vercel deprecated 2026-04-07 | Azure Container Apps + Front Door |
| Self-hosted GitHub Actions runners | Deprecated 2026-03-15 | GitHub-hosted runners + Azure Pipelines pool |
| n8n / Cloudflare / DigitalOcean / Supabase / Mailgun / Wix usage | All deprecated | Azure-native equivalents per CLAUDE.md deprecation table |
| Semantic Kernel for new IPAI agent code | Superseded by MAF (Rule 25) | `microsoft/agent-framework` |
| New code in legacy `Insightpulseai/*` repos | Migration target = `Insightpulse-ai/*` | Author in new org |
| `db_host = db` literal in Odoo config | Overrides ACA env vars (cost ipai-odoo-dev rev 8 last week) | Omit `db_*` config; let entrypoint translate `HOST` env var |
| Self-defining business measures in Pulser specialist code | Specialists CONSUME measures from semantic models, do NOT define them | Cite `platform/ssot/air/semantic_models.yaml` |
| NOASSERTION-licensed accelerator marked vendoring_allowed | License gate per `accelerators.yaml` | Pattern-extract only; do NOT vendor |
| Mutating Odoo records without AGT approval band | Rule 30 + `PULSER_OPERATING_CONTRACT.md` | Declare approval band; bands ₱5K / ₱50K / ₱500K |
| Filing BIR forms before close-task gate clears | "Close-then-file, never file-then-close" doctrine | Check `bir.month.end.run.get_blocking_tasks_for_form()` first |

## Coding conventions

- **Python**: 3.12, FastAPI for HTTP, Pydantic for envelopes, `--break-system-packages --ignore-installed` if pip in Debian-managed runtime (per Dockerfile fix)
- **Bicep first**, Terraform only when AVM Terraform module is required and Bicep equivalent missing (per `infra/CLAUDE.md`)
- **Naming**: hyphenated CAF default (`rg-ipai-dev-data-sea`); compact lowercase for strict-rule resources (Fabric capacity = `fcap<org><domain><env>` regex `^[a-z][a-z0-9]*$`; Storage = `st<org><env><role>` regex `^[a-z0-9]{3,24}$`)
- **YAML SSOT files** validated by `python3 -c "import yaml; yaml.safe_load(open(...))"` — no markdown backticks inside YAML strings
- **Markdown files** — IDE Python linter false-positives are noise; ignore unless real Markdown error

## Commit conventions

```
feat|fix|refactor|docs|test|chore(scope): description
```

| Scope | When |
|---|---|
| `chore(oca)` | OCA layer / submodules / locks |
| `chore(repo)` | Repo-wide maintenance |
| `chore(ci)` | Workflows / gating / pre-commit |
| `chore(deps)` | Dependencies / toolchain |
| `feat(spec)` | Spec bundle authoring |
| `feat(ssot)` | SSOT YAML changes |
| `feat(governance)` | Governance doc changes |
| `feat(architecture)` | Architecture doc changes |
| `feat(boards)` | Azure Boards tree updates |
| `feat(registry)` | Accelerator registry entries |

## Operating contract

- Output: Outcome (1-3 lines) + Evidence + Verification (pass/fail) + Changes shipped
- No "here's a guide", no time estimates, no UI clickpaths
- Verify before commit when possible
- Mark TodoWrite items complete IMMEDIATELY after finishing
- Trust but verify: an agent's summary describes intent, not necessarily what happened — check actual changes

## Repo-local extensions

(Append repo-specific rules below this line.)
