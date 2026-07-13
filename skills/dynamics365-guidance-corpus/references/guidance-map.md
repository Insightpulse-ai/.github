# Guidance Map

This reference condenses the user-provided `microsoftdocs-dynamics365-guidance`
snapshot into routing guidance.

## Core Entry Points

| Section | Use For | Notes |
| --- | --- | --- |
| `guidance/overview.md` | high-level orientation | Defines guidance, major content types, and section purposes. |
| `guidance/index.yml` | hub navigation | Best for understanding how Microsoft groups the corpus. |
| `guidance/agent-templates/*` | AI-agent scenario guidance | Cross-product and product-specific agent templates. |
| `guidance/business-processes/*` | process mapping and implementation process design | Includes process levels, process families, Mavim, and Azure DevOps template guidance. |
| `guidance/implementation-guide/*` | Success by Design methodology | Strategize through Operate, plus architecture, ALM, security, data, testing, training. |
| `guidance/reference-architectures/*` | topology and integration examples | Use for architecture shape, not for normative product limits. |
| `guidance/resources/*` | tools, samples, and implementation assets | Includes product-specific resource indexes. |
| `guidance/fasttrack/*` | FastTrack motion | Eligibility, onboarding, workshops, migration, FAQ. |
| `guidance/implementation-portal/*` | Implementation Portal usage | Project onboarding, telemetry, project reviews. |
| `guidance/develop/*` | CE UI/UX design guidance | Design principles and component guidance. |
| `guidance/migrate/*` | on-premises to online migration | AIM program and migration overview. |
| `guidance/roles/*` | role-based orientation | Functional consultant, solution architect, certifications. |
| `guidance/techtalks/*` | recorded technical depth | Good for topic discovery and concrete examples. |

## Implementation Guide

Use `implementation-guide/*` when the user is asking how to run a Dynamics 365
implementation, not which product feature exists.

### Stage Model

- `Discover`
- `Initiate`
- `Implement`
- `Prepare`
- `Operate`

### Common Topics

- solution architecture design pillars
- implementation strategy
- process-focused solution design
- project governance
- change management
- environment strategy
- ALM
- data management
- integrations
- testing
- training
- transition to support
- security
- service solution / operate posture

## Agent Templates

Use `agent-templates/*` when the user is scouting AI use cases, asking what
prebuilt agent concepts Microsoft describes, or needs a product-specific
starting point. See `agent-templates.md` for the detailed matrix.

## Business Processes

Use `business-processes/*` when the user wants:

- end-to-end process families
- level naming rules
- scenarios versus system processes versus test cases
- Mavim integration guidance
- Azure DevOps business-process-catalog template guidance

See `business-process-catalog.md` for the detailed structure.

## Reference Architectures

Use `reference-architectures/*` for:

- Dynamics 365 plus Azure topology patterns
- Dataverse integration patterns
- contact center and Copilot architecture examples
- finance / supply chain / commerce integration shapes

Do not use these pages as proof that a customer deployment already has that
topology. Treat them as pattern guidance.

## Resources

Use `resources/*` for implementation assets and examples. Product-specific hubs
called out in the snapshot:

- `resources/cs-index.yml`
- `resources/field-service-index.yml`
- `resources/fin-index.yml`
- `resources/scm-index.yml`

These are the right routing targets when the user needs samples, setup steps,
or implementation aids rather than conceptual methodology.

## FastTrack and Implementation Portal

Use `fasttrack/*` for:

- eligibility
- onboarding
- workshops
- go-live and implementation guidance in the FastTrack program

Use `implementation-portal/*` for:

- portal onboarding
- project profiling
- project reviews
- telemetry and insights

## Design, Migration, Roles, TechTalks

- `develop/*`: UI/UX and customer-engagement app design guidance
- `migrate/*`: cloud migration and AIM motion
- `roles/*`: people and role orientation
- `techtalks/*`: video-backed technical guidance and topic overviews
