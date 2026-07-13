# Auth And Pipelines

This reference summarizes the authentication and pipeline posture called out in
the upstream README.

## Prerequisites

The upstream README lists:

- Power Platform environment or environments with Copilot Studio
- Service Principal or App Registration with appropriate permissions
- either a GitHub repo using the template or an Azure DevOps project with Repos
  and Pipelines

## Preferred Authentication Posture

The starter recommends secret-minimized authentication.

### GitHub Actions

Preferred approach:

- federated credentials
- App Registration in Microsoft Entra ID
- configure as Application User in Power Platform
- add repo or environment variables required by the workflows

Variables called out in the README:

- `AZURE_CLIENT_ID`
- `AZURE_TENANT_ID`
- environment-specific `POWERPLATFORM_ENVIRONMENT_URL`

### Azure DevOps

Preferred approach:

- Workload Identity Federation service connections
- App Registration in Microsoft Entra ID
- configure as Application User in Power Platform
- update `.pipelines/environment-variables.yml`

Values called out in the README include:

- `authorEnvironmentUrl`
- `authorServiceConnection`

The README also says downstream environments are configured directly in the
`targetEnvironments` parameter of `.pipelines/build-and-deploy.yml`, including:

- `environmentUrl`
- `serviceConnectionName`

## Authentication Boundaries

- WIF and federated credentials are preferred over static secrets.
- Power Platform still requires application-user alignment for the service
  principal or app registration.
- Separate authoring and downstream service connections cleanly.

## Pipeline Decision Rules

- Use GitHub Actions when the repo’s engineering control plane is already
  GitHub-centric.
- Use Azure DevOps when the delivery organization already standardizes on
  Azure DevOps service connections, repo, and pipeline governance.
- Avoid running two independent deploy-authority lanes unless the control split
  is intentional and documented.

## Practical Adaptation Rules

- Keep export manual if the team wants controlled source refresh from dev.
- Keep PR validation fast and structural.
- Keep build-and-deploy tied to governed branch policy and downstream
  environment gates.
- Store environment configuration in reviewable files, not ad hoc operator
  memory.
