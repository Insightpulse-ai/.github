# Operating Posture

This reference captures the administration, support, and local-boundary signals
from the Microsoft Learn article and the repo's existing Odoo translation notes.

## Administration Posture

The Microsoft article says Power Platform and SAP integration and solution
development should be treated as enterprise-grade initiatives.

It recommends a centralized team that includes:

- key stakeholders
- product owners
- business analysts
- Power Platform administrators and developers
- SAP admins (`S-User`)
- SAP functional analysts / BASIS roles

Use this as the upstream operating baseline.

## Support Posture

The article says:

- templates and agents are published `as is`
- support is available through `Templates for Power Platform` on GitHub

The GitHub support surface is described as the place to:

- log questions
- access template and agent assets
- access template and agent release updates
- access template and agent support resources

## Local Boundary

This repo already contains local translation notes in:

- `docs/power-platform/power-platform-and-odoo.md`
- `docs/power-platform/publisher-prefix-decision.md`

Those files translate Microsoft SAP patterns into Pulser/Odoo benchmark
language, for example:

- SAP ERP -> Odoo
- SAP Setup Assistant -> Pulser Odoo Setup Assistant
- SAP Procurement Template -> Pulser BIR / ERP exception pattern
- SAP Integration Assistant -> Pulser ERP Integration Assistant

Use that translation carefully:

- as benchmark or naming guidance
- as upstream pattern comparison
- not as proof of adopted SAP or Power Platform runtime dependency

## Practical Rule

When answering in this repo:

- preserve the Microsoft baseline as Microsoft baseline
- preserve the Pulser/Odoo translation as local benchmark interpretation
- do not collapse the two into one claimed implementation
