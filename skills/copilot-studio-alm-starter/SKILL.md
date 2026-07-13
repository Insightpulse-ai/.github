---
name: copilot-studio-alm-starter
description: Use when setting up, reviewing, or adapting the Microsoft `copilot-alm-starter` repository pattern for Copilot Studio or Power Platform solution ALM, especially export/build/deploy pipelines, GitHub Actions versus Azure DevOps pipeline choices, workload identity federation, solution unpacking, environment-specific settings, managed downstream deployment, Power Platform pipeline solution tables, and Copilot-generated deployment notes in pipelines. Triggers: "copilot alm starter", "copilot studio ALM", "Power Platform ALM starter", "export-solution", "build-and-deploy", "validate-pr", "Workload Identity Federation", "pipeline table reference", "DeploymentStageRun", "DeploymentPipeline", "deployment notes", "AI deployment notes".
---

# Copilot Studio ALM Starter

## Source Authority

- Official upstream repository:
  - `https://github.com/microsoft/copilot-alm-starter`
- Upstream README-derived references in this skill:
  - `references/starter-shape.md`
  - `references/auth-and-pipelines.md`
  - `references/pipeline-table-reference.md`
  - `references/copilot-deployment-notes.md`

Treat the upstream starter as a pattern library and bootstrap scaffold, not as
runtime proof that an environment is correctly governed.

## Use For

- bootstrap Power Platform / Copilot Studio ALM from a Microsoft starter repo
- compare GitHub Actions and Azure DevOps pipeline lanes for the same solution
- define repo structure for unpacked solutions and environment settings
- document export, build, validation, and downstream deployment flow
- set up workload identity federation instead of secret-based auth
- explain how unmanaged dev source becomes managed downstream artifacts
- interpret the Dataverse tables behind the Power Platform pipeline solution
- map pipeline run troubleshooting to `DeploymentStageRun` and related tables
- explain or summarize Copilot-generated deployment notes in Power Platform
  pipelines

## Do Not Use For

- claiming a repo using this starter is production-ready by default
- treating exported solution source as proof that downstream environments match
- storing long-lived secrets when WIF or federated credentials are available
- using the starter to justify maker edits in test or prod as the ALM model
- deploying directly from documentation alone

## Required Context

Collect these before giving implementation guidance:

- CI/CD platform: GitHub Actions, Azure DevOps, or both
- source environment and downstream environment list
- whether the asset is a Copilot Studio agent inside a broader Power Platform
  solution
- auth posture: federated credentials or existing secret-based setup
- whether the user wants bootstrap guidance, repo-shape guidance, or pipeline
  adaptation

## Workflow

1. Start from the repo shape.

- Use `references/starter-shape.md`.
- Expect folders for workflows or pipelines, docs, scripts, solutions, and
  environment-specific settings.

2. Route schema-level questions correctly.

- Use `references/pipeline-table-reference.md` when the request is about
  Dataverse pipeline tables, run state, validation payloads, or deployment
  stage execution details.

3. Route deployment-notes feature questions correctly.

- Use `references/copilot-deployment-notes.md` when the request is about AI
  deployment notes, prerequisites, rollout caveats, or the per-pipeline enable
  or disable setting.

4. Choose the delivery lane.

- `export`: pull solution from authoring environment and create a PR
- `validate-pr`: check solution structure and fast validation
- `build-and-deploy`: build and deploy to downstream environments on governed
  branch flow

5. Preserve Power Platform ALM discipline.

- author in dev
- export unmanaged source to Git
- build deployable artifacts
- deploy managed artifacts downstream

6. Prefer WIF over static secrets.

- GitHub Actions: federated credentials
- Azure DevOps: workload identity federation service connections
- Application User setup in Power Platform remains required

7. Keep environment settings explicit.

- solution source belongs under `solutions/`
- deployment settings belong under `settings/`
- per-environment variables must remain distinct and reviewable

## Decision Rules

- The starter supports both GitHub Actions and Azure DevOps; choose one
  authority lane per implementation unless there is a strong reason for both.
- Reusable scripts can be shared across both CI/CD platforms, but environment
  auth and variable wiring differ.
- Downstream deployment should be driven from governed branch and pipeline
  events, not direct maker changes.
- Use managed deployment posture downstream even if the source export comes from
  unmanaged dev state.
- Use the pipeline table reference as a schema aid for debugging and reporting,
  not as proof that the upstream starter itself provisions or governs those
  tables.
- Keep rollout and region caveats when discussing Copilot-generated deployment
  notes; do not imply universal availability.

## Output Template

```markdown
Starter lane: <github-actions|azure-devops|mixed>
Authoring model: <dev export to git>
Downstream model: <managed deployment>
Auth posture: <github federated credentials|azure devops WIF|other>
Repo shape:
- solutions/
- settings/
- <workflow or pipeline lane>

Primary risks:
- <risk>
- <risk>
```

## References

- `references/starter-shape.md`
- `references/auth-and-pipelines.md`
- `references/pipeline-table-reference.md`
- `references/copilot-deployment-notes.md`
