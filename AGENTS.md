# InsightPulseAI Organization Agent Policy

This repository is the canonical GitHub-native control surface for Insightpulse-ai
organization-wide agent and delivery governance.

This file is intentionally stored in `Insightpulse-ai/.github` because the local aggregate
folder `Insightpulse-ai/` is an editor workspace, not a real GitHub repository. Do not attempt
to push workspace-root-only commits to a phantom `Insightpulse-ai/Insightpulse-ai` remote.

> **Canonical policy source, not automatic runtime inheritance.** A private `.github` repo does
> not propagate most community-health defaults; GitHub Copilot reads repo custom instructions
> from `.github/copilot-instructions.md` *inside the active repo* (or org settings); and Codex
> discovers `AGENTS.md` from the active project root down. So this file is the durable policy
> source — repos that need runtime behavior should carry their own thin repo-local `AGENTS.md`
> that references this one.

## Scope

This policy applies to organization-level guidance, routing, and governance. The workspace root
is treated as a control plane. Product/runtime implementation belongs in the owning repository.

## Authority boundaries

| Area | Owning repository |
|---|---|
| Org-wide GitHub standards, templates, reusable workflows | `.github` |
| Enterprise custom Copilot agent profiles | `.github-private` |
| Cross-repo strategy, architecture, governance, evidence rollups | `docs` |
| Scanners, validators, generators, docs-to-deploy, policy-as-code, governed-delivery-system | `automations` |
| Reusable scaffolds and starter templates | `templates` |
| Microsoft Business Apps delivery: D365 F&O, Dataverse, Power Platform, Copilot | `business-apps` |
| Agent runtime, orchestration, memory/tool contracts, eval contracts | `agent-platform` |
| Fabric, Power BI, lakehouse, semantic models, analytics products | `data-intelligence` |
| Azure IaC, landing zones, AVM/Bicep modules, policy | `infra` |
| Partner Center, AppSource, Marketplace packaging, certification evidence | `marketplace-publishing` |
| MCP gateway and non-native interoperability | `mcp-gateway` |
| Design tokens, brand, design-system assets | `design` |
| Odoo extension / localization / edge-workflow runtime | `odoo` |

> Note: the control-plane implementation repo is `automations` (plural). `automation` (singular)
> is a reserved future-split alias; it does not exist today.

## Workspace control-plane rule

The root aggregate workspace is not a product repository.

Root-level policy MAY describe: cross-repo strategy, executable plans, governance, architecture,
evidence, templates, repo routing, ownership boundaries.

Root-level policy MUST NOT become: product runtime code, deployable solution source,
repo-specific implementation docs, repo-specific release evidence, repo-specific skills,
repo-specific evals, repo-specific contracts.

## One concept, one home

- `docs` owns cross-repo strategy, governance, exec plans, architecture, and evidence.
- `business-apps` owns Business Apps specs, D365 F&O / Power Platform solution source, and release evidence.
- `agent-platform` owns agent runtime, orchestration, memory/tool contracts, and evals.
- `automations` owns scanners, validators, policy-as-code, generators, docs-to-deploy, governed-delivery-system.
- `templates` owns reusable scaffolds, not production baselines.
- `marketplace-publishing` owns offer packages, Partner Center metadata, certification, and publish evidence.

If a file does not clearly belong to one of those owners, place it under `docs/strategy/inbox/`
with an owner-review note instead of creating a new root-level runtime lane.

## AGENTS.md propagation rule

This file is the canonical organization policy source. For actual Codex/agent execution inside a
repository, each repo that needs runtime behavior should have its own repo-local `AGENTS.md` or
generated policy include. Do not assume this file is automatically applied to every repo.

Recommended follow-up:

- Keep this file as the org source.
- Add thin repo-local `AGENTS.md` files where execution occurs.
- Link each repo-local file back to this file and to `docs/governance/ownership-matrix.yaml`.
- Keep implementation-specific agent instructions in the owning repo.

## GitHub Copilot instruction rule

Do not treat this file as a replacement for GitHub Copilot repository custom instructions. Use:

- `.github/copilot-instructions.md` for repository-wide Copilot instructions.
- `.github/instructions/*.instructions.md` for path-scoped Copilot instructions.
- Organization Copilot custom instructions in GitHub org settings when org-level Copilot behavior must be enforced.
- `.github-private/agents/*.agent.md` for enterprise custom Copilot agents.

## Custom-agent boundary

Enterprise custom Copilot agent profiles live in `Insightpulse-ai/.github-private/agents/*.agent.md`.
Do not define the following in org-wide instructions or agent profiles without a separately
approved governance change: MCP servers; secrets; production deployment behavior; Partner Center
publish behavior; billing/payout/private-offer mutation; LCS asset upload or deploy; autonomous
ERP mutation; D365 F&O period-close state change; D365 F&O tax-setup change.

## Delivery authority

GitHub is the authority for: source, pull requests, code review, branch protection, reusable
workflows, repo-local automation, agent governance.

Azure DevOps is the formal delivery authority for: Epic → Feature → PBI/Bug → Task hierarchy;
governed release pipelines; Azure Test Plans / UAT evidence; D365 F&O X++ build/package/LCS
release evidence; production validation evidence.

Partner Center is the authority for: Marketplace offer setup; pricing/plans; billing/payout
operations; private offers; certification/submission operations.

## Release and mutation gates

Agents may draft, review, scan, summarize, and propose pull requests.

Agents must NOT directly: deploy to production; import managed solutions into production; publish
Marketplace offers; change pricing/billing/payouts/private-offer terms; upload or deploy D365 F&O
LCS assets; mutate ERP business data; close Azure Boards items without child-rollup evidence.

All mutation-capable operations require explicit approval, audit trail, and release evidence.

## ISV delivery doctrine (thin overlay)

Ship the smallest owned managed solution that wraps native Microsoft capabilities and donor
templates. Do not publish a broad product suite first. D365 F&O stays the SoR; Dataverse stores
workflow/config/evidence only; Power Automate gates write-like actions; no X++ extension in a
first release.

## Source links

- Cross-repo governance map: `docs/governance/ownership-matrix.yaml`
- Control-plane policy + staged migration: `docs/governance/workspace-control-plane.md`
- Root-folder guardrails: `docs/governance/root-folder-guardrails.yaml`
- Enterprise custom agents: `.github-private/agents/`
- Business Apps authority: `business-apps/`
- Control-plane implementation: `automations/`
