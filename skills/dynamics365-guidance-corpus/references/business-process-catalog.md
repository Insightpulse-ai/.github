# Business Process Catalog

This reference summarizes the business-process guidance in the user-provided
snapshot, including process levels, major process families, and the Azure
DevOps template guidance.

## Process Levels

Use these rules when the user asks how Microsoft structures the catalog or how
to classify a process artifact.

| Level | Name | Purpose | Naming Rule |
| --- | --- | --- | --- |
| 1 | End-to-end process | full business outcome flow | `This to That` |
| 2 | Business process area | major grouped activities within the end-to-end process | verb-noun pair |
| 3 | Business process | distinct business function within an area | verb-noun pair, business-oriented, not system-specific |
| 4 | Scenario / pattern | product-specific execution variant | verb-noun pair plus product and optional deployment mode, industry, or partner solution |
| 5 | System process | UI-bound user action within a scenario | verb phrase reflecting the user action |
| 6 | Test case | validation steps, inputs, and expected results | test title tied to a business process |

## Classification Rules

- `Scenario` is product-specific.
- `Business process` should stay system-agnostic.
- `System process` should be traceable to a form, page, or UI element.
- `Test case` should capture prerequisites, steps, and expected results.
- New level-2 process areas require stronger governance than new lower-level
  process rows.

## End-to-End Process Families

The snapshot hub lists these process families:

1. Acquire to dispose
2. Case to resolution
3. Concept to market
4. Design to retire
5. Forecast to plan
6. Hire to retire
7. Inventory to deliver
8. Order to cash
9. Plan to produce
10. Source to pay
11. Project to profit
12. Prospect to quote
13. Record to report
14. Service to cash
15. Administer to operate

Use these when mapping a request to the correct process lane.

## When To Use Business-Process Guidance

Use `business-processes/*` when the user wants:

- process decomposition
- process-family routing
- naming conventions for catalog entries
- scenario versus system-process distinctions
- Mavim guidance
- Azure DevOps import/template guidance

Do not use it as the main source for product API behavior or low-level feature
support.

## Mavim Guidance

The snapshot positions Mavim as a business-process-management and
transformation layer that:

- visualizes and customizes the catalog
- supports process modeling and governance
- integrates with Azure DevOps
- helps with Success by Design, especially strategy and process-focused design

Use Mavim guidance when the user is asking about process modeling,
process-to-delivery traceability, or process governance.

## Azure DevOps Template Guidance

The snapshot includes several articles about using the catalog as an Azure
DevOps project template.

### Main Topics Covered

| Topic | Use For |
| --- | --- |
| project/process/work-item-type creation | inherited Agile process setup and custom work-item model |
| page-layout automation | Python-driven layout creation from Excel templates |
| teams and area paths | team creation, area hierarchy, assignment |
| backlog configuration | custom backlog levels and team views |
| troubleshooting | common script and API limitations |
| deliverables tree | what each deliverable work-item type means |
| field reference | what fields are intended to capture |

### Deliverable Work-Item Types Called Out

- Requirement
- Workflow
- Report
- Integration
- Configuration
- Enhancement
- Documentation
- Job
- Migration
- Personalization
- Security
- Workshop

Use these docs when the user wants to understand the Microsoft-recommended ADO
shape for a Dynamics 365 implementation, not when they need a generic Agile
primer.

## Success by Design Tie-In

The business process catalog is positioned as a process-first implementation
surface that complements Success by Design by:

- enabling fit-to-standard analysis
- aligning stakeholders on "to-be" processes
- connecting process design to implementation and delivery artifacts
- supporting training, onboarding, and continuous improvement after go-live

## Answer Pattern

When responding about the catalog:

1. name the process family
2. identify the correct level
3. explain the naming rule
4. separate business intent from product-specific scenario detail
5. if relevant, point to Mavim or Azure DevOps template guidance as the next
   step
