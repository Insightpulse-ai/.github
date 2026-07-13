# FastTrack Implementation Agent Catalog

This reference summarizes the `Implementation Agents` area of
`microsoft/Dynamics-365-FastTrack-Implementation-Assets`.

## Portfolio Summary

These agents are positioned as cross-functional implementation assets for
Dynamics 365 delivery teams rather than single-product end-user copilots.

| Agent | Primary lane | Core benefit | Folder |
| --- | --- | --- | --- |
| Release Planner Helper Agent | Planning | automated discovery, analysis, and work-item creation for release waves | `Release Planner/` |
| Trace Parser Agent | Diagnostics | reduces manual performance-trace analysis from hours to minutes | `Trace Parser/` |

## Release Planner Helper Agent

Use when the task is about:

- searching and analyzing Microsoft release plans
- identifying upcoming Dynamics 365 features
- understanding timelines or business value of new features
- creating work items in Azure DevOps or Jira from release analysis

Stated product focus:

- Dynamics 365 Finance
- Dynamics 365 Supply Chain Management
- Dynamics 365 Commerce

Stated components:

- MCP Server in TypeScript/Node.js that queries the Microsoft Release Planner
  API
- Copilot Studio Agent for natural-language release planning

## Trace Parser Agent

Use when the task is about:

- F&O performance troubleshooting
- trace upload and import flows
- conversational analysis of trace data
- combining trace access with remediation guidance

Stated benefit:

- reduces D365 F&O trace-analysis work from roughly 6 to 8 hours to about 5 to
  10 minutes

Stated components:

- `TraceParserMCP`: Data API Builder-based MCP server exposing trace data
  through SQL views and stored procedures
- `TraceParserWeb`: Blazor Server web app with Azure Function for ETL trace
  upload and import
- Copilot Studio Agent for natural-language trace analysis

## Routing Rules

| If the user asks about... | Start here |
| --- | --- |
| release waves, feature discovery, work-item creation | Release Planner Helper Agent |
| performance traces, diagnostics, remediation guidance | Trace Parser Agent |
| what exists in the repo and how the assets differ | Portfolio summary first, then both agents |
