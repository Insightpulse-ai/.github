---
name: power-platform-skills-marketplace
description: Use when evaluating, installing, adapting, or documenting the Microsoft `power-platform-skills` plugin marketplace for Claude Code or GitHub Copilot CLI, especially Power Pages, model apps, code apps, canvas apps, PAC CLI-driven workflows, marketplace installation, local plugin development, and tool-permission posture. Triggers: "power platform skills", "power-platform-skills", "Power Pages plugin", "model apps plugin", "code apps plugin", "canvas apps plugin", "PAC CLI plugin", "Canvas Authoring MCP".
---

# Power Platform Skills Marketplace

## Source Authority

- Official upstream repository:
  - `https://github.com/microsoft/power-platform-skills`
- Upstream README-derived references:
  - `references/marketplace-shape.md`
  - `references/install-and-trust.md`

Treat the upstream repo as a Microsoft-authored plugin marketplace for agent
tooling, not as proof that any local Power Platform implementation is already
correctly governed.

## Use For

- evaluate Microsoft-authored Power Platform plugins for agent-assisted
  development
- choose between Power Pages, model apps, code apps, MCP apps, and canvas apps
  plugin lanes
- document marketplace install flow for Claude Code or GitHub Copilot CLI
- explain PAC CLI-centered workflows and plugin prerequisites
- adapt upstream plugin ideas into repo-local skills or workflows
- review tool-permission posture before enabling high-autonomy plugin sessions

## Do Not Use For

- blindly installing all plugins into a governed environment
- widening shell or write permissions without local review
- treating plugin availability as proof of production readiness
- replacing repo-local ALM, security, or approval policy with upstream defaults
- assuming Canvas Authoring or PAC-based flows fit every Power Platform team

## Required Context

Collect these before recommending a path:

- target surface: Power Pages, model-driven apps, code apps, or canvas apps
- runtime: Claude Code, GitHub Copilot CLI, or both
- whether the user wants marketplace install guidance or repo-local adaptation
- whether `pac` CLI is already available
- whether the session can safely allow shell and write tools

## Workflow

1. Pick the plugin lane.

- `power-pages`: site creation and deployment
- `model-apps`: generative pages for model-driven apps. If the request is about
  actual page generation or `/genpage`, hand off to the narrower local
  `model-apps-genpage` skill.
- `code-apps`: code apps connected through Power Platform connectors. Route
  general code-app build and connector work to the narrower local
  `power-apps-code-apps` skill. If the request is specifically about adding the
  Microsoft Copilot Studio connector or `ExecuteCopilotAsyncV2`, hand off again
  to the narrower `code-apps-mcscopilot` skill.
- `mcp-apps`: MCP-focused Power Platform app workflows. Treat this as a
  distinct lane when the request is about Model Context Protocol app patterns
  rather than standard pages, model apps, or code apps.
- `canvas-apps`: canvas authoring via Canvas Authoring MCP server

2. Start with marketplace shape.

- Use `references/marketplace-shape.md`.
- Confirm whether the need is plugin installation, local plugin development, or
  idea extraction into local skills.

3. Prefer the minimum required install path.

- Quick installer if the goal is broad bootstrap in a trusted environment.
- Manual marketplace add and plugin install if the user wants a narrower lane.

4. Review tool-permission posture before use.

- These plugins may invoke file edits, shell commands, PAC CLI, node, or MCP
  servers.
- Use `references/install-and-trust.md` to classify the approval posture.

5. Preserve repo-local governance.

- Translate useful upstream patterns into local skills when possible.
- Keep PAC, shell, and deployment commands within this repo’s approval and ALM
  boundaries.

## Decision Rules

- Prefer single-plugin installation over installing the full marketplace unless
  the user explicitly wants the full bootstrap.
- Treat `pac` CLI as a core dependency for this ecosystem.
- Treat canvas-apps as a distinct lane because it depends on Canvas Authoring
  MCP and `.pa.yaml` flows rather than the same stack as the other plugins.
- Auto-approval examples from upstream are convenience patterns, not local
  policy.

## Output Template

```markdown
Plugin lane: <power-pages|model-apps|code-apps|mcp-apps|canvas-apps>
Runtime: <claude|copilot-cli|both>
Install posture: <quick installer|manual single-plugin install|local plugin dev>
Key prerequisites:
- <item>
- <item>

Permission posture:
- <safe recommendation>

Local adaptation:
- <use upstream directly|translate into local skill|hybrid>
```

## References

- `references/marketplace-shape.md`
- `references/install-and-trust.md`
