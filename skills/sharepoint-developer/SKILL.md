---
name: sharepoint-developer
description: Use when building, routing, or reviewing SharePoint development work, especially SharePoint Framework (SPFx), SharePoint Embedded, Microsoft Graph for SharePoint sites and content, SharePoint REST, webhooks, site templates/site scripts, and SharePoint Online customization choices. Triggers: "sharepoint dev", "sharepoint framework", "spfx", "sharepoint embedded", "sharepoint graph", "sharepoint rest", "sharepoint webhook", "site script", "site template", "pnp sharepoint".
---

# SharePoint Developer

## Source Authority

- Official Microsoft Learn entrypoint:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/`
- Core SharePoint developer docs:
  - `https://learn.microsoft.com/en-us/sharepoint/dev/spfx/sharepoint-framework-overview`
  - `https://learn.microsoft.com/en-us/sharepoint/dev/spfx/set-up-your-development-environment`
  - `https://learn.microsoft.com/en-us/sharepoint/dev/embedded/overview`
  - `https://learn.microsoft.com/en-us/graph/sharepoint-concept-overview`
  - `https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/get-to-know-the-sharepoint-rest-service`
  - `https://learn.microsoft.com/en-us/sharepoint/dev/apis/webhooks/overview-sharepoint-webhooks`
  - `https://learn.microsoft.com/en-us/sharepoint/dev/declarative-customization/site-design-overview`
  - `https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/sharepoint-add-ins`
- Local routing reference:
  - `references/solution-routing.md`

Treat Microsoft Learn as authoritative for model selection, support posture,
toolchain versions, and retirement status.

## Use For

- choose the correct SharePoint extensibility or integration model
- scaffold or review SharePoint Framework work
- decide between Microsoft Graph and SharePoint REST
- design SharePoint webhook or site-template automation
- route external app document-storage scenarios to SharePoint Embedded
- flag legacy SharePoint Add-in usage that should be replaced

## Do Not Use For

- starting new SharePoint Online work on the SharePoint Add-in model
- relying on unsupported page DOM or CSS hooks in SPFx
- treating SharePoint as architecture or source-of-record authority outside its content surface
- broad tenant or content mutation without explicit approval and evidence
- assuming Graph, REST, and Embedded are interchangeable

## Required Context

Collect these before implementation guidance:

- target platform: SharePoint Online, SharePoint Server, Teams, Viva, or external app
- scenario type: UI customization, content API, provisioning, eventing, or document storage
- auth posture: delegated, app-only, or tenant admin setup
- mutation posture: read-only, draft-producing, or approval-gated write
- tenant boundary: internal enterprise solution or multitenant ISV solution

## Workflow

1. Classify the scenario first.

- page or host customization inside SharePoint, Teams, or Viva: `SPFx`
- API-only document and file storage for an external or multitenant app: `SharePoint Embedded`
- unified Microsoft 365 site/list/library access across workloads: `Microsoft Graph`
- SharePoint-specific APIs or gaps not covered by Graph: `SharePoint REST`
- change notifications for lists or document libraries: `SharePoint webhooks`
- repeatable site provisioning and standardization: `site templates and site scripts`
- legacy maintenance only: `SharePoint Add-ins`

2. Apply the current support posture.

- for SharePoint Online customization, prefer `SPFx`
- do not propose new SharePoint Online Add-ins; that model was deprecated on
  `2023-11-27` and fully retired on `2026-04-02`
- if the task targets SPFx v1.22+, use the Heft-based toolchain guidance

3. Constrain the implementation shape.

- keep SharePoint as the content and collaboration surface, not the workspace truth
- keep writes approval-gated when the task affects tenant content or structure
- use the smallest supported API surface that satisfies the requirement

4. Validate the lane-specific prerequisites.

- SPFx: tenant, Node.js LTS, tooling, host target
- Embedded: container model, Graph APIs, multitenant boundary
- Graph/REST: exact resource type and permission posture
- Webhooks: notification endpoint, validation flow, renewal plan
- Site templates: SharePoint Online support and provisioning scope

5. Produce a lane-specific answer.

- selected model
- reason it fits
- blocking prerequisites
- exact docs to use next
- risks, especially around legacy or mutation paths

## Decision Rules

- `SPFx` is the default customization model for modern SharePoint Online work.
- `SPFx` is also the preferred path when the same component must surface in
  SharePoint, Teams, or Viva.
- `SharePoint Embedded` is for API-only app storage built on Microsoft 365 file
  and document services.
- `Microsoft Graph` is the first choice when the scenario spans SharePoint and
  other Microsoft 365 data surfaces.
- `SharePoint REST` is for SharePoint-specific operations or compatibility
  cases, not as a default just because it exists.
- `site templates` and `site scripts` are SharePoint Online only.
- `webhooks` cover list item and document library change notifications and need
  renewal before the `180` day subscription limit.
- new SharePoint Online work should not target `SharePoint Add-ins`.

## Output Template

```markdown
Scenario: <customization|content-api|eventing|provisioning|embedded-storage|legacy>
Chosen lane: <SPFx|Graph|REST|webhooks|site templates|SharePoint Embedded|legacy add-in maintenance>
Why it fits:
- <reason>

Auth posture:
- <delegated|app-only|admin setup>

Mutation posture:
- <read-only|draft-producing|approval-gated write>

Next docs:
- <url>
- <url>

Risks:
- <legacy, support, permission, or tenant-impact note>
```

## References

- `references/solution-routing.md`
