# Templates Vs Agents

This reference summarizes the Microsoft Learn article `What are templates and
prebuilt agents for Microsoft Power Platform and SAP?`

## Core Split

| Asset family | What it is | Primary use |
| --- | --- | --- |
| Templates | frameworks for configuring, deploying, and managing SAP solutions on Power Platform | build or customize enterprise-grade solutions |
| Agents | LLM-based assistants that translate business goals into SAP NetWeaver tasks | discover BAPIs, RFCs, and table reads needed for a goal |

## Templates

The source says templates can be:

- deployed as-is
- customized and extended
- used as guides for building complex enterprise-grade solutions

During design, templates help makers understand:

- how system data is accessed and organized in Power Apps
- how workflows are automated by Power Automate cloud flows
- how a solution can be enhanced or extended for organization-specific needs

### Named Microsoft template surfaces

The article points readers to:

- `Templates for Power Platform` on GitHub
- `SAP Procurement template for Power Platform`
- `SAP Setup Assistant`
- `Microsoft Copilot for Finance SAP Collections template`

## Agents

The source says agents are:

- advanced LLM-based assistants
- focused on Power Platform + SAP integration and solution development
- designed to provide installation-specific insights

During design, the article says an agent helps a maker discover:

- which SAP BAPIs are needed
- which RFCs are needed
- which table reads are needed

### Named Microsoft agent surfaces

The article points readers to:

- `Integration assistant for SAP solutions`
- `Account assistant for SAP solutions`

## Routing Rules

| If the user asks about... | Start here |
| --- | --- |
| deployment scaffold, example solution, workflow shape | Templates |
| SAP operation discovery, BAPI/RFC/table-read guidance | Agents |
| the whole Microsoft acceleration surface | Both |
