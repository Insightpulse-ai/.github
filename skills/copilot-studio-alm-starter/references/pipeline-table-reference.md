# Pipeline Table Reference

This reference summarizes the Microsoft Learn article `Pipeline table
reference` for the Power Platform pipeline solution.

Source:

- https://learn.microsoft.com/en-us/power-platform/developer/pipelines/table-reference
- https://learn.microsoft.com/en-us/power-platform/developer/pipelines/table-reference#deploymentartifact-deployment-artifact

## Source Signals

- The page explicitly says access may require authorization.
- The page states it defines the tables used in the Power Platform Pipeline
  solution.
- The visible page footer shows `Last updated on 2023-03-16`.

If the user asks for current behavior, availability, or newly added fields,
re-verify against the live Microsoft Learn page or Dataverse metadata.

## Shared Column Caveat

For brevity, the source omits common columns present on all tables, including:

- `CreatedBy`
- `CreatedOn`
- `ModifiedBy`
- `ModifiedOn`
- `OwnerId`
- `VersionNumber`
- `statecode`

Treat the article as a focused schema summary, not a full Dataverse entity dump.

## Core Tables

| Table | Purpose | Most useful fields |
| --- | --- | --- |
| `DeploymentArtifact` | stores exported solution artifacts | `ArtifactVersion`, `GeneratedOn`, managed and unmanaged artifact files |
| `DeploymentEnvironment` | stores pipeline-participating environments | `EnvironmentId`, `EnvironmentType`, `ValidationStatus`, `ErrorMessage` |
| `DeploymentPipeline` | stores pipeline configuration records | `DeploymentPipelineId`, `Name`, `Description` |
| `DeploymentStage` | stores stage configuration and ordering | `DeploymentPipelineId`, `PreviousDeploymentStageId`, `TargetDeploymentEnvironmentId` |
| `DeploymentStageRun` | stores stage execution state | `ArtifactVersion`, `DeploymentSettingsJson`, `Operation`, `OperationStatus`, `StageRunStatus`, `ValidationResults`, `ErrorMessage` |
| `DeploymentStageRunStatus` | stores suboperation/background-step detail | `Operation`, `OperationStatus`, `SubOperation`, `Details`, `ErrorMessage` |

## Interpretation Rules

### DeploymentArtifact

Use this table when the question is:

- what artifact record was generated for a pipeline export
- which artifact version a pipeline run is using
- whether managed and unmanaged files were stored on the artifact record

Important fields:

- `ArtifactVersion`
- `GeneratedOn`
- `ArtifactFile`
  - stores the managed artifact file
  - the source says it is not valid for create
- `ArtifactFileUnmanaged`
  - stores the unmanaged artifact file
  - the source says it is not valid for create

### DeploymentEnvironment

Use this table when the question is:

- whether an environment is treated as development vs target
- whether environment validation succeeded or failed
- what environment-level validation error was recorded

Important fields:

- `EnvironmentType`
  - `200000000`: Development Environment
  - `200000001`: Target Environment
- `ValidationStatus`
  - `200000000`: Pending
  - `200000001`: Success
  - `200000002`: Failed
- `ErrorMessage`

### DeploymentStage

Use this table when the question is:

- how a pipeline is ordered
- what target environment a stage deploys to
- whether a stage has prerequisites

Important fields:

- `PreviousDeploymentStageId`
- `TargetDeploymentEnvironmentId`

### DeploymentStageRun

This is the main troubleshooting table for run state.

Use it when the question is:

- what version was deployed
- whether a run is validating vs deploying
- whether the run started, succeeded, failed, or is pending
- what deployment settings payload was captured
- what validation or deployment error occurred

Important fields:

- `DeploymentSettingsJson`
- `Operation`
  - `200000201`: Validate
  - `200000202`: Deploy
- `OperationStatus`
  - `200000000`: NotStarted
  - `200000001`: Started
  - `200000002`: Succeeded
  - `200000003`: Failed
  - `200000004`: Pending
- `StageRunStatus`
  - `200000000`: NotStarted
  - `200000001`: Started
  - `200000002`: Succeeded
  - `200000003`: Failed
- `SubOperation`
  - `200000101`: Executing Pre-step
  - `200000102`: Retrieving Artifact Configuration
  - `200000103`: Validating Artifact Configuration
  - `200000104`: Retrieving Artifact
  - `200000105`: Deploying Artifact
  - `200000106`: Executing Post-step
- `ValidationResults`
- `ErrorMessage`

### DeploymentStageRunStatus

Use this table when the question is:

- which background sub-step failed
- what suboperation details were recorded
- how to distinguish overall run state from lower-level execution state

This is the per-suboperation companion to `DeploymentStageRun`.

## Practical Routing

| If the user asks about... | Start here |
| --- | --- |
| pipeline configuration record | `DeploymentPipeline` |
| stage ordering or target environment | `DeploymentStage` |
| environment validation | `DeploymentEnvironment` |
| run-level validation or deploy failure | `DeploymentStageRun` |
| background step detail inside a run | `DeploymentStageRunStatus` |

## Adaptation Notes

- Use this reference to explain Dataverse schema and debug status fields.
- Do not treat these tables as direct evidence that a repo follows the
  `copilot-alm-starter` pattern.
- The starter repo and the pipeline solution are adjacent ALM concerns: one is
  a source-control and CI/CD scaffold, the other is the underlying service-side
  pipeline data model.
