# Skill Routing

This reference summarizes the code-apps plugin skill map from the upstream
`plugins/code-apps/AGENTS.md`.

## Primary Skill Lanes

| Skill | Use For |
| --- | --- |
| `/create-code-app` | scaffold, configure, build, and deploy a new code app |
| `/deploy` | build and deploy an existing code app |
| `/list-connections` | find connection IDs |
| `/add-datasource` | router to the correct add-* connector skill |
| `/add-connector` | generic fallback for unsupported connectors |
| `/add-dataverse` | Dataverse models and services |
| `/add-sharepoint` | SharePoint Online connector |
| `/add-azuredevops` | Azure DevOps connector |
| `/add-teams` | Microsoft Teams connector |
| `/add-excel` | Excel Online (Business) connector |
| `/add-onedrive` | OneDrive for Business connector |
| `/add-office365` | Office 365 Outlook connector |
| `/add-mcscopilot` | Copilot Studio agent connector |

## Routing Rules

- If the connector is known, choose the narrowest matching add-* skill.
- If the connector is unknown or unsupported, use `/add-connector`.
- If the task is just to discover connection IDs, use `/list-connections`
  first.
- For Copilot Studio agent invocation, route to the narrower local
  `code-apps-mcscopilot` skill.

## Plugin Shared Resources

The upstream AGENTS file also points to shared plugin resources such as:

- shared instructions
- connector reference
- development standards
- memory bank
- planning policy
- preferred environment
- version check

Treat those as the plugin’s cross-cutting context surfaces when adapting the
workflow into local skills.
