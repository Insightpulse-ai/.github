# Agent Templates

This reference summarizes the agent-template pages in the provided
`microsoftdocs-dynamics365-guidance` snapshot.

## Usage Rules

- Use this reference to compare template intent, product fit, and caveats.
- Preserve status notes from the docs. Several template families explicitly say
  they are not yet ready for download and point to an interest form instead.
- If the user asks which templates are actually available today, verify against
  current Microsoft sources.

## Family Overview

| Family | Products | Use For | Status Signal |
| --- | --- | --- | --- |
| Service agent templates | Dynamics 365 Customer Service / Contact Center | deflection, case automation, compliance, QA | Docs say not yet ready for download. |
| Commerce agent templates | Dynamics 365 Commerce, some SCM overlap | retail operations, reconciliation, fulfillment, monitoring | Docs use signup flow via include; verify live availability. |
| Customer Insights agent templates | Dynamics 365 Customer Insights - Journeys | event operations and invitation handling | Docs say not yet available for download. |
| Implementation agent templates | Cross-product implementation teams | release planning and diagnostics | Docs say not yet available for download. |
| Project Operations document reader | Dynamics 365 Project Operations | extract SOW / engagement data into project setup | Doc says template not yet available for download. |

## Service Agent Templates

| Template | Core Purpose | Channels | Notable Caveat |
| --- | --- | --- | --- |
| After Hours Service Agent | triage after-hours requests and protect on-call staff | voice, chat, email | emergency triage, not generic service desk replacement |
| Automate Routine Queries Agent | deflect routine inquiries with self-service AI | voice, chat, email, SMS, social | emphasizes multi-intent orchestration |
| Automated Case Follow-up Agent | send follow-up emails and close stale cases by rule | email | configurable automation vs review mode |
| Case Categorization and Enrichment Agent | populate case fields and routing signals from interactions | email, chat, voice, SMS, social | focuses on enrichment during intake and conversation |
| Generate Customer Response Letter Agent | draft complaint response letters | chat, email, voice | regulated correspondence with human review |
| Financial Health and Eligibility Prescreening Agent | collect missing information and documents before processing | chat, voice, email | structured prescreening and reminders |
| Q&A Generative and Verbatim Responses Agent | match questions to knowledge and return exact approved text | chat, email, voice | designed for sensitive or regulated responses |
| Service Level Adjustment Agent | detect vulnerability signals and adapt service posture | voice, chat, email | emphasizes fair treatment and accessibility |
| Service Quality Evaluation Agent | score cases and conversations against QA criteria | cases, voice, live chat | evaluation framework and coaching outputs |

## Commerce Agent Templates

| Template | Core Purpose | Notes |
| --- | --- | --- |
| Adaptive Skills Policy Agent | run approved enterprise processes through policy-driven execution | uses MCP server for finance and operations apps |
| Inventory Fulfillment Agent | answer ATP / availability questions and execute fulfillment path | oriented to POS, Teams, and call-center use |
| Payment Reconciliation Agent | reconcile retail transactions and settlement files | exception-oriented finance operations |
| Store Monitoring Agent | conversational monitoring of POS telemetry | explicitly read-only monitoring and triage posture |

## Customer Insights Agent Templates

| Template | Core Purpose | Notes |
| --- | --- | --- |
| Event Management Agent | create events, publish them, and send invitations via approved operations | operations catalog stored in Dataverse |
| Event Registration Agent | process invitation replies and create registrations or declines | form-less, email-based registration flow |

## Implementation Agent Templates

| Template | Core Purpose | Notes |
| --- | --- | --- |
| Release Planner Helper Agent | analyze release plans and create planning work items | Finance, SCM, Commerce focus |
| Trace Parser Agent | conversational performance diagnostics for F&O traces | pairs trace analysis with Microsoft Learn guidance |

## Project Operations Template

| Template | Core Purpose | Notes |
| --- | --- | --- |
| Document Reader Agent | extract project and commercial details from SOW-style documents | supports controlled create/update of project and contract setup |

## Product-to-Template Routing

| If the user asks about... | Start Here |
| --- | --- |
| Customer-service automation, deflection, compliance, QA | Service agent templates |
| Retail operations, fulfillment, POS monitoring, reconciliation | Commerce agent templates |
| Event invitations, registration, journey-triggered event ops | Customer Insights agent templates |
| Release planning, diagnostics, cross-project delivery aids | Implementation agent templates |
| Project setup from SOW or engagement letter | Document Reader Agent |

## Required Products Commonly Mentioned

Across the snapshot, the most common prerequisites are:

- Microsoft Copilot Studio
- Copilot Studio Credits Capacity
- the relevant Dynamics 365 workload
- sometimes Dataverse, Power Platform services, Azure services, or Microsoft 365

Treat these as documented prerequisites, not proof that the user already has
the required licenses or deployment posture.
