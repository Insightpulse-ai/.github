# Architecture And CLI

This reference summarizes the key doctrine from the upstream
`plugins/code-apps/AGENTS.md`.

## What The Plugin Is

The upstream file describes the plugin as:

- building and deploying Power Apps code apps
- React + Vite + TypeScript
- connected to Power Platform through connectors
- deployed via `npx power-apps push`

## Connector-First Principle

The source states:

- Power Apps code apps run in a sandbox
- direct HTTP calls such as `fetch`, `axios`, or Graph API do not work at
  runtime
- all external data access must go through Power Platform connectors

This is the primary architectural guardrail for the plugin lane.

## Generated Services

The source says `npx power-apps add-data-source` generates typed assets in
`src/generated/`:

- `src/generated/models/{Name}Model.ts`
- `src/generated/services/{Name}Service.ts`

Always use those generated services for data access in this workflow.

## CLI Doctrine

The upstream plugin says:

- the Power Apps CLI is installed locally via npm as part of the app template
- use `npx power-apps <verb>` from the project directory
- no PowerShell wrapper is needed for the normal CLI flow

Representative commands listed in the source:

```bash
npx power-apps push
npx power-apps add-data-source -a ...
npx power-apps list-connections
```

## Scaffolding Doctrine

The source says to scaffold new projects with:

```bash
npx degit microsoft/PowerAppsCodeApps/templates/vite {folder} --force
```

Do not replace this with `git clone` or manual folder creation.
