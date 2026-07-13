---
name: copilot-skill-upstreams
description: Use when evaluating, sourcing, comparing, or adapting upstream agent skills, skill bundles, plugins, or Copilot customization patterns for this workspace. Route requests between MicrosoftDocs Agent-Skills curated bundles and github/awesome-copilot community resources, preserve trust boundaries, and prefer Microsoft-authored guidance for baseline bundle selection while treating third-party skills as inspect-before-adopt references.
---

# Copilot Skill Upstreams

## Source Authority

- Upstream references:
  - `.github/skills/copilot-skill-upstreams/references/upstreams.md`
- Related local references:
  - `web/apps/prismalab/BUNDLES.md`
  - `web/apps/prismalab/TOOLS.md`

## Use For

- compare Microsoft-authored and community skill catalogs
- choose whether to start from a curated bundle, a single skill, or a plugin
- classify upstream content as baseline, reference-only, or inspect-before-adopt
- identify when a local skill should be created instead of copying an upstream one
- source bundle and marketplace ideas for repo-local skill ecosystems

## Do Not Use For

- blind installation of third-party skills or plugins
- copying upstream code, prompts, or assets into governed product surfaces without review
- production-readiness claims based only on upstream popularity or stars
- replacing repo-local authority, SSOT, or acceptance criteria with upstream examples

## Workflow

1. Classify the upstream.

- MicrosoftDocs `Agent-Skills`: curated Microsoft-authored Azure and platform skill corpus with role-based bundles.
- `microsoft/power-platform-skills`: Microsoft-authored plugin marketplace for
  Power Platform development workflows across Claude Code and GitHub Copilot.
- `github/awesome-copilot`: community catalog of agents, skills, instructions,
  plugins, hooks, workflows, cookbook recipes, and related tooling surfaced
  through both the repo and its website.

2. Decide the trust level before recommending adoption.

- Prefer MicrosoftDocs Agent-Skills for baseline bundle structure, role-based grouping, and Microsoft-aligned service coverage.
- Prefer `microsoft/power-platform-skills` when the task is specifically about
  Power Platform plugin lanes, PAC CLI workflows, or Microsoft-authored
  marketplace install patterns.
- Treat `awesome-copilot` as a discovery and pattern library, not a default authority.
- Use `awesome-copilot` when the user needs breadth, install-flow examples,
  plugin-marketplace patterns, or a machine-readable catalog via `llms.txt`.
- For any third-party item, require inspection of the specific skill or plugin before reuse.

3. Choose the adaptation pattern.

- Bundle selection problem: start from Microsoft bundle logic.
- Community inspiration problem: search `awesome-copilot` for patterns, then translate only the ideas needed into a repo-local skill.
- Repo-local implementation problem: create or update local skills rather than depending on external runtime installation flows.

4. Preserve repo-local doctrine.

- Keep repo-local `AGENTS.md`, spec files, SSOT, and validation gates as the actual authority.
- Use upstreams to inform structure, taxonomy, and examples only.
- Do not widen permissions, mutation scope, or secret handling because an upstream skill does so.

## Recommendation Rules

- If the user asks "where do I start", recommend a curated Microsoft bundle first.
- If the user explicitly asks for the `DevOps & Automation Bundle`, treat it as
  the role-focused choice for DevOps engineers or platform teams working across
  CI/CD, monitoring, and automation.
- If the user explicitly asks for the `Full-Stack Azure Bundle`, treat it as a
  breadth-first choice for Azure architects or senior engineers, not as the
  default answer for narrow repo-scoped work.
- If the user asks for breadth of examples, plugin ecosystems, or community patterns, include `awesome-copilot` with a trust warning.
- If the user asks to operationalize an upstream skill in this repo, create a local skill artifact instead of pointing the runtime at the remote marketplace.
- If a task maps to an existing local skill, prefer the local skill over any upstream equivalent.

## References

- `.github/skills/copilot-skill-upstreams/references/upstreams.md`
