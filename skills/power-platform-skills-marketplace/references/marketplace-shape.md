# Marketplace Shape

This reference summarizes the `microsoft/power-platform-skills` README.

## What The Repo Is

The upstream repo describes itself as:

- official agent skills and plugins for Power Platform development by Microsoft
- a plugin marketplace for Claude Code and GitHub Copilot
- a collection of plugins that provide skills, agents, and commands for
  building on Power Platform

## Plugin Lanes

| Plugin | Use For | Stack / Notes |
| --- | --- | --- |
| Power Pages | create and deploy Power Pages sites | currently supports code sites with React, Angular, Vue, or Astro |
| Model Apps | build and deploy generative pages for model-driven apps | React + TypeScript + Fluent, deployed via PAC CLI |
| Code Apps | build and deploy Power Apps code apps via connectors | React + Vite + TypeScript, deployed via PAC CLI |
| MCP Apps | MCP-oriented Power Platform app workflows | present in the current `plugins/` directory; inspect the plugin directly for narrower behavior |
| Canvas Apps | author Power Apps canvas apps | `.pa.yaml` via Canvas Authoring MCP server, requires .NET 10 SDK |

## Installation Shapes

### Quick Install

The upstream README offers a Node-based installer that:

- installs `pac` CLI if needed
- detects available tools such as Claude Code and GitHub Copilot CLI
- registers the plugin marketplace
- installs all listed plugins
- enables auto-update

This is a broad bootstrap path suited to trusted dev environments.

### Manual Install

The upstream README documents a manual flow:

1. add the marketplace
2. install the desired plugin only

Example commands shown in the README:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install power-pages@power-platform-skills
/plugin install model-apps@power-platform-skills
/plugin install code-apps@power-platform-skills
/plugin install canvas-apps@power-platform-skills
```

## Local Development Shape

The README describes local plugin development by launching Claude Code with a
specific plugin directory, one plugin at a time. That is useful for:

- testing a single plugin lane
- developing or modifying plugin behavior locally
- understanding each plugin without installing the whole marketplace

## Repo Structure

The README calls out these top-level areas:

- `.claude-plugin/` marketplace manifest
- `.claude/` settings for auto-allowed tools
- `plugins/` plugin implementations
- `scripts/`
- `evals/`
- `shared/skills/`

Use this when the user wants to understand how Microsoft is packaging a
Power Platform-focused marketplace rather than a single standalone skill.

## Current Plugin Tree Note

The current `plugins/` directory at the source repo shows these plugin folders:

- `canvas-apps`
- `code-apps`
- `mcp-apps`
- `model-apps`
- `power-pages`

When the plugin tree and README ever diverge, prefer the actual current plugin
directory for lane discovery.
