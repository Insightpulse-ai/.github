# SharePoint Solution Routing

Use this reference when the request says "SharePoint" but the correct
implementation lane is still unclear.

## Choose The Lane

| Scenario | Default lane | Why |
|---|---|---|
| Custom web part, extension, Teams tab via SharePoint host, Viva Connections customization | `SPFx` | Primary supported customization model for modern SharePoint Online |
| External or multitenant app needs Microsoft 365-backed file storage without SharePoint UX | `SharePoint Embedded` | API-only document platform with file storage containers |
| App needs SharePoint sites, lists, libraries, and other M365 data together | `Microsoft Graph` | Unified Microsoft 365 API surface |
| SharePoint-specific operation, existing REST-heavy code, or Graph gap | `SharePoint REST` | Direct SharePoint API surface |
| React to list or document library changes without polling | `webhooks` | Notification-driven integration path |
| Standardize site creation, branding, lists, and repeatable setup | `site templates and site scripts` | Declarative provisioning for SharePoint Online |
| Existing legacy Online add-in that must be understood or retired | `legacy add-in maintenance` | Add-in model is retired for SharePoint Online as of `2026-04-02` |

## Current Support Notes

- `SPFx` is the recommended replacement for SharePoint Add-ins in SharePoint
  Online.
- `SPFx v1.22+` uses the Heft-based toolchain.
- The current Microsoft Learn setup guidance for `SPFx v1.22.*` points to
  `Node.js v22 LTS`.
- `site templates` and `site scripts` are supported only in SharePoint Online.
- `webhook` subscriptions cannot exceed `180` days and must be renewed.

## Guardrails

- Do not start new SharePoint Online extensibility on the retired Add-in model.
- Do not depend on SharePoint page DOM structure or CSS internals in SPFx.
- Do not treat Graph and REST as interchangeable until the exact resource and
  permission requirements are known.
- Do not propose tenant-wide or content-wide writes without approval context.

## Primary Docs

- SharePoint dev hub:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/`
- SPFx overview:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/spfx/sharepoint-framework-overview`
- SPFx environment setup:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/spfx/set-up-your-development-environment`
- SharePoint Embedded:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/embedded/overview`
- Graph SharePoint API overview:
  - `https://learn.microsoft.com/en-us/graph/sharepoint-concept-overview`
- SharePoint REST:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/get-to-know-the-sharepoint-rest-service`
- SharePoint webhooks:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/apis/webhooks/overview-sharepoint-webhooks`
- Site templates and site scripts:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/declarative-customization/site-design-overview`
- SharePoint Add-ins retirement context:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/sharepoint-add-ins`
