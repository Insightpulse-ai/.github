# Prereqs And Runtime

This reference focuses on prerequisites, tech stack, and runtime posture from
the upstream plugin README.

## Prerequisites

The upstream README lists:

- Node.js LTS for all skills
- PAC CLI `>= 2.3.1` for schema generation and deployment

Treat PAC availability and version as a hard prerequisite for this plugin lane.

## Installation Shapes

### Marketplace Install

The upstream README shows:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install model-apps@power-platform-skills
```

### Local Clone

The upstream README also shows launching Claude with the local plugin dir:

```text
claude --plugin-dir /path/to/power-platform-skills/plugins/model-apps
```

## Permission Posture

The plugin README expects multiple tools during a session. Its example allowlist
includes:

- `Bash(pac *)`
- `Bash(node *)`
- `Bash(powershell *)`

Treat these as upstream examples only. Prefer the narrowest allowlist that still
supports the actual workflow.

## Technology Stack

The upstream README describes:

- React 17 + TypeScript for generated page code
- Fluent UI V9 via `@fluentui/react-components`
- single-file architecture with `export default GeneratedComponent`
- DataAPI through `props.dataApi` for typed CRUD against Dataverse tables
- PAC CLI for `generate-types` and `upload`
- Playwright for optional browser verification

## Adaptation Rules

Use the upstream plugin directly when:

- the team wants Claude or Copilot plugin runtime behavior
- PAC-based page generation is acceptable in the local workflow
- the environment is trusted enough for the required shell tools

Translate into local skill guidance when:

- the team wants the workflow knowledge but not the live plugin runtime
- repo-local approval policy is stricter than the upstream examples
- the work needs a reviewed, narrower prompt and command surface
