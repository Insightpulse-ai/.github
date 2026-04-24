# Insightpulse AI

**Microsoft-first AI operating platform.** We package and configure Microsoft canonical baselines (Azure AI Foundry, Microsoft Agent Framework, Agent Governance Toolkit, Azure Verified Modules, Odoo CE + OCA) into deployable offers, then ship a thin IPAI delta for Philippines-specific business logic.

## Repositories

| Repo | Purpose | Status |
|------|---------|--------|
| [`odoo`](https://github.com/Insightpulse-ai/odoo) | Odoo 18 runtime composition. CE 18 + OCA 18.0 submodules + `addons/ipai/` thin delta. | Live |
| [`platform`](https://github.com/Insightpulse-ai/platform) | Microsoft-first agent runtime composition. Registry, packages, marketplace, evals, integrations. | Live |
| [`docs`](https://github.com/Insightpulse-ai/docs) | Package catalog, GTM narratives, architecture decisions, customer-facing docs. | Live |
| [`web`](https://github.com/Insightpulse-ai/web) | Web apps and product shells. Fluent UI v9 + React 19 + TypeScript. | Live |
| [`.github`](https://github.com/Insightpulse-ai/.github) | Org-wide standards, CODEOWNERS, templates, workflows. | Live |
| `infra` | Azure landing zones, shared networking, identity, monitoring, AVM module composition. | Next |

## Doctrine

1. **Upstream-first.** If Microsoft, OCA, or another canonical source ships it, we adopt it. We do not fork. Pin as dependency, build thin delta only.
2. **Composition over construction.** Our repos assemble upstream baselines. They do not re-author what upstream maintains.
3. **Azure-native only.** No Supabase. No n8n. No Vercel. No Cloudflare. No DigitalOcean. No Wix.
4. **Evidence-backed claims.** Every capability claim ships with a verification artifact: Odoo test run, Playwright smoke, schema validation, CI workflow result, or runtime health check.

## Canonical SDLC Doctrine

Insightpulse-ai uses a **spec-driven, agent-assisted, human-gated SDLC**. Specs define intent, coding agents accelerate implementation, CI/CD validates every change, and human approval remains the final promotion gate for production-impacting changes.

Reference: [`ADR-0009 — Agentic, Spec-Driven SDLC as Canonical Engineering Doctrine`](https://github.com/Insightpulse-ai/docs/blob/main/adrs/ADR-0009-agentic-sdlc-pattern.md)

Adoption roadmap: [`AGENTIC_SDLC_ADOPTION_ROADMAP.md`](https://github.com/Insightpulse-ai/docs/blob/main/architecture/AGENTIC_SDLC_ADOPTION_ROADMAP.md)

## Contributing

Read [`CONTRIBUTING.md`](https://github.com/Insightpulse-ai/.github/blob/main/CONTRIBUTING.md). Every new content repo ships with the bootstrap contract: working Quick Start, `make bootstrap` target, root `.env.example`, concise `CLAUDE.md` (≤ 200 lines).

## Legacy monorepo

The legacy `Insightpulseai/odoo` monorepo (7.4GB, single-repo) is reference-only. Content is migrated into the new 12-repo structure intentionally, under the current bootstrap contract. Legacy doctrine is not canonical for the new org unless migrated and reviewed.
