# Starter Shape

This reference summarizes the repo shape and operating model described in the
`microsoft/copilot-alm-starter` README.

## What The Starter Is

The upstream repo describes itself as:

- a lightweight ALM toolkit for Copilot Studio agents
- CI/CD pipelines, best practices, and deployment guidance
- support for both GitHub Actions and Azure DevOps Pipelines

## Intended Scope

The starter is for Power Platform solutions with a focus on Copilot Studio
agents. It provides:

- export, build, and deployment workflows
- recommended repo structure
- step-by-step guides
- reusable automation scripts across both CI/CD platforms

## Expected Repository Structure

| Path | Purpose |
| --- | --- |
| `.github/workflows/` | GitHub Actions export, build/deploy, and PR validation workflows |
| `.pipelines/` | Azure DevOps pipeline definitions and shared variables |
| `docs/` | setup and operational guidance |
| `scripts/` | reusable PowerShell automation shared across CI/CD systems |
| `solutions/` | unpacked Power Platform solution source |
| `settings/` | per-solution, per-environment deployment settings |

## Pipeline Shapes

### GitHub Actions

| Workflow | Trigger | Purpose |
| --- | --- | --- |
| `export-solution.yml` | manual | export from dev and create PR |
| `build-and-deploy.yml` | push to `main` | build and deploy downstream |
| `validate-pr.yml` | pull request | validate solution structure and checks |

### Azure DevOps Pipelines

The upstream README describes the same three lanes for Azure DevOps:

| Pipeline | Trigger | Purpose |
| --- | --- | --- |
| `export-solution.yml` | manual | export from dev and create PR |
| `build-and-deploy.yml` | push to `main` | build and deploy downstream |
| `validate-pr.yml` | pull request | validate solution structure and checks |

## ALM Model Implied By The Starter

1. Build in a dev environment with Copilot Studio / Power Platform.
2. Export solution source into Git.
3. Review changes through PR flow.
4. Build deployable artifact in CI/CD.
5. Deploy to downstream environments from governed branch flow.

This aligns with the normal Power Platform pattern of unmanaged authoring in dev
and managed delivery downstream.

## When To Use This Starter

Use it when the user wants:

- a Microsoft-authored bootstrap for Copilot Studio ALM
- a dual GitHub Actions / Azure DevOps template
- a clean repo structure for solutions and environment settings
- lightweight starter guidance rather than a large enterprise accelerator
