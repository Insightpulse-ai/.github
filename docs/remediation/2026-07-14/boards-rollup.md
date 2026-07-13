# Azure Boards child rollup

Project: `business-apps`

The project uses the Azure Boards Basic process. It provides `Epic`, `Issue`, and
`Task`; `Feature`, `Product Backlog Item`, and `Bug` do not exist. Changing the
project process is approval-bound. The requested logical hierarchy is therefore
encoded without a process mutation as:

```text
Epic 15457
└── Issue 15458: [Feature] Source Repository Health and Remediation
    ├── Issue 15459-15478: [PBI] one per repository
    └── Task 15479-15513: one per validated finding
```

## Parent hierarchy

| Logical type | ID | Title |
| --- | ---: | --- |
| Epic | [15457](https://dev.azure.com/insightpulse/business-apps/_workitems/edit/15457) | Organization Engineering Remediation 2026-07-14 |
| Feature | [15458](https://dev.azure.com/insightpulse/business-apps/_workitems/edit/15458) | [Feature] Source Repository Health and Remediation |

## Repository PBI mapping

| Repository | ID |
| --- | ---: |
| `.github` | 15459 |
| `.github-private` | 15460 |
| `accelerators-catalog` | 15461 |
| `agent-platform` | 15462 |
| `api-samples` | 15463 |
| `automations` | 15464 |
| `business-apps` | 15465 |
| `business-dev` | 15466 |
| `data-intelligence` | 15467 |
| `design` | 15468 |
| `docs` | 15469 |
| `infra` | 15470 |
| `Insightpulse-ai` | 15471 |
| `marketplace-publishing` | 15472 |
| `mcp-gateway` | 15473 |
| `odoo` | 15474 |
| `platform` | 15475 |
| `prismaconsulting` | 15476 |
| `templates` | 15477 |
| `web` | 15478 |

## Finding task mapping

| Finding | Task | Finding | Task |
| --- | ---: | --- | ---: |
| GOV-PROTECT-001 | 15479 | SEC-COVERAGE-001 | 15480 |
| ENV-GATE-001 | 15481 | CODEOWNERS-001 | 15482 |
| GOV-FILES-001 | 15483 | AGENT-CI-001 | 15484 |
| API-GOV-001 | 15485 | API-READY-002 | 15486 |
| AUTO-GOV-001 | 15487 | AUTO-CI-002 | 15488 |
| AUTO-OWN-003 | 15489 | BA-CICD-001 | 15490 |
| BA-SEC-002 | 15491 | BA-SUP-003 | 15492 |
| BA-CICD-004 | 15493 | DOCS-CMD-001 | 15494 |
| INFRA-CI-001 | 15495 | DATA-CI-001 | 15496 |
| WORKSPACE-GIT-001 | 15497 | MKT-CI-001 | 15498 |
| MCP-SEC-001 | 15499 | MCP-OIDC-002 | 15500 |
| ODOO-CI-001 | 15501 | ODOO-DEP-002 | 15502 |
| ODOO-GOV-003 | 15503 | ODOO-SEC-004 | 15504 |
| ODOO-PINS-005 | 15505 | ODOO-HYGIENE-006 | 15506 |
| PLATFORM-CI-001 | 15507 | PRISMA-BUILD-001 | 15508 |
| PRISMA-SEC-002 | 15509 | TPL-PAGES-001 | 15510 |
| DEVEX-DC-001 | 15511 | SUPPLY-PIN-001 | 15512 |
| WEB-REL-001 | 15513 |  |  |

All items are initially `To Do`. A task moves only with focused PR, commit, test,
review, and pipeline evidence. Production evidence is attached only after a
separately authorized deployment.
