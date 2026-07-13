# Organization engineering remediation baseline

Baseline date: 2026-07-14 (Asia/Manila)

Executive verdict: **NO-GO**

This directory is the canonical, read-only-first baseline for the twenty accessible,
non-archived source repositories in `Insightpulse-ai`. The inventory was collected
from the GitHub API before remediation branches changed repository content or
settings. Findings are tracked in [`findings.yaml`](findings.yaml), with Azure
Boards evidence in [`boards-rollup.md`](boards-rollup.md).

## Repository health matrix

| Repository | Visibility | Branch | Language | Size KiB | Main status | Purpose / authority | Disposition |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| `.github` | public | `main` | Python | 54 | success | Organization standards and reusable governance | conditional; governance drift |
| `.github-private` | private | `main` | n/a | 5 | no checks | Private organization profile | conditional; no validation |
| `accelerators-catalog` | private | `main` | Python | 99 | success | Accelerator catalog | conditional; PR/release controls |
| `agent-platform` | private | `main` | Python | 1,247 | failure | Governed agent runtime | blocked; broken conformance |
| `api-samples` | private | `main` | Shell | 13 | success | MCP/ERP reference samples | **NO-GO; P0 write contract** |
| `automations` | internal | `main` | Python | 493 | success | Azure-native orchestration | **NO-GO; production target control** |
| `business-apps` | private | `main` | Python | 241,631 | success | D365 F&O SoR; Dataverse workflow/evidence | **NO-GO; P0 release gate and open secret alert** |
| `business-dev` | internal | none | n/a | 0 | n/a | Uninitialized placeholder | `not_applicable` until initialized |
| `data-intelligence` | private | `main` | Python | 458 | failure | Fabric/data workloads | blocked; authentication/configuration |
| `design` | private | `main` | n/a | 8 | success | Static design assets | conditional; Codespaces exclusion unverified |
| `docs` | private | `main` | n/a | 1,689 | no checks | Organization documentation | conditional; no checks and stale commands |
| `infra` | private | `main` | Bicep | 258 | failure | Azure infrastructure source | blocked; validation/deploy failures |
| `Insightpulse-ai` | private | `main` | Python | 172,689 | success | Multi-repository workspace/control surface | blocked; unreconstructable gitlinks |
| `marketplace-publishing` | private | `main` | TypeScript | 356 | success | Marketplace/AppSource packaging | **NO-GO; incomplete build and no CI** |
| `mcp-gateway` | private | `main` | Python | 73 | success | Governed MCP boundary | **NO-GO; command injection and release gates** |
| `odoo` | private | `main` | Python | 4,389 | failure | Odoo 18/OCA scoped runtime; subordinate to D365 F&O SoR | **NO-GO; broken CI/deploy and public write path** |
| `platform` | private | `main` | Python | 3,998 | failure | Shared platform services | blocked; governance scanner contradiction |
| `prismaconsulting` | private | `main` | TypeScript | 7,192 | failure | Public consulting web application | **NO-GO; browser credential design and broken build** |
| `templates` | private | `main` | Shell | 17,699 | failure | Reusable templates and Dev Container profile SSOT | blocked; Pages and profile drift |
| `web` | private | `main` | JavaScript | 71,365 | success | Public web properties | **NO-GO; direct production deployment path** |

`Main status` is the status-check rollup returned for the default branch at baseline
capture. `No checks` is not a clean disposition.

## Cross-organization controls

- Only eight repositories expose branch-protection rules. None requires status
  checks or an approving review.
- Default GitHub Actions token permissions are read-only in all initialized
  repositories, but individual workflows contain validated write-capable paths.
- Secret scanning, push protection, and Dependabot security updates are enabled
  together only in `business-apps`; `.github` has secret scanning and push
  protection but not Dependabot security updates. Alert APIs are unavailable in
  most other repositories, so their absence is not evidence of safety.
- No repository contains a Dev Container feature lockfile or repository-native
  Dev Container validation workflow at baseline.
- Existing Dev Container profiles use mutable installers/features or suppress
  required bootstrap failures. The template catalog lacks the profiles described
  by the strategy.
- Production-named environments without reviewer gates exist in `mcp-gateway`,
  `odoo`, and `web`; `.github` also contains a misplaced production environment.
- GitHub Issues are treated as intake only. No matching Azure Boards remediation
  hierarchy existed at baseline.

## Inspection limits

- The authenticated principal lacks `admin:org` and `admin:org_hook`; organization
  rulesets, Codespaces policies/exclusions, prebuild policy, inherited secrets, and
  webhook configuration could not be inspected.
- Code scanning, Dependabot, and secret-scanning APIs return unavailable/forbidden
  where GitHub security features are disabled. Those repositories are unassessed,
  not clean.
- Production data, credentials, deployment targets, ERP, Dataverse, and Azure
  runtime state were not mutated.
- Docker is unavailable on the inspection host. Container builds must be proven by
  PR CI or an approved remote builder.
- Azure DevOps production approvals, artifacts, Test Plans, and deployment health
  require separate live readback and are not inferred from GitHub status.

## Closure rule

A finding closes only after the original failure is reproduced or asserted, the
minimal fix passes repository-native validation, the diff is focused, the PR and
commit are recorded, required review succeeds, and Azure Boards child evidence is
attached. Production deployment remains separately authorized.
