# Copilot Deployment Notes

This reference summarizes the Microsoft Learn article `Use Copilot to generate
deployment notes in pipelines`.

Source:

- https://learn.microsoft.com/en-us/power-platform/alm/copilot-deployment-notes-pipelines

## Source Signals

- The visible page says access may require authorization.
- The visible page footer shows `Last updated on 2025-01-06`.

If the user asks whether this feature is available in a specific region, tenant,
or environment today, re-verify against live Microsoft sources and the actual
pipeline host environment.

## What The Feature Does

- When deploying solutions in a Power Platform pipeline, makers can generate AI
  deployment notes.
- The generated summary pre-fills the deployment notes field.
- The intent is to help admins, approvers, or viewers understand what the
  deployed solution does and contains without manually opening the solution.

## Important Caveats

Preserve these caveats from the source:

- the capability is powered by Azure OpenAI Service
- it is in process of rolling out
- it might not be available in every region yet
- it may be subject to usage limits or capacity throttling

Do not describe it as universally available unless re-verified.

## Prerequisites

The source lists these prerequisites:

- one or more pipelines already created and associated with the development
  environment
- access to run a pipeline
- the `AI deployment notes` setting enabled in the Deployment Pipeline
  Configuration app for each pipeline that should use the feature

## Enablement Posture

The source text visible here explicitly calls out the pipeline-level setting:

- `AI deployment notes` must be enabled in the Deployment Pipeline
  Configuration app

This means feature access is not just a documentation concept; it is governed
per pipeline in the host environment configuration app.

## Disable Flow

The source says AI-generated deployment notes are enabled by default for
pipelines in Power Platform. To disable for a specific pipeline:

1. Open the Deployment Pipeline Configuration app in the pipelines host
   environment.
2. Select `Pipelines`.
3. Open the target pipeline.
4. Set `AI deployment notes` to `Disabled`.
5. Refresh the maker experience if it is still open.

## Practical Routing

| If the user asks about... | Start here |
| --- | --- |
| what deployment notes are for | feature summary |
| why notes are not appearing | prerequisites and rollout caveats |
| where to enable or disable the feature | Deployment Pipeline Configuration app |
| whether the capability is guaranteed in their region | rollout caveats and re-verification |

## Adaptation Notes

- Use this reference for feature explanation and operational caveats.
- Do not treat it as proof that a repo using `copilot-alm-starter` has this
  feature enabled.
- Distinguish the starter repo from the pipeline service feature:
  - the starter repo is a source-control and CI/CD scaffold
  - AI deployment notes are a service-side pipeline experience feature
