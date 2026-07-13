# Insightpulse-ai Codespaces strategy

Owner: platform team

Last reconciled: 2026-07-14

## Control model

Dev Container configuration is repository-local. The organization `.github`
repository cannot inject a container into source repositories. When a repository
has no configuration, Codespaces can use a generic default configuration.

Reusable source profiles live in
[`Insightpulse-ai/templates/devcontainers`](https://github.com/Insightpulse-ai/templates/tree/main/devcontainers).
Because Dev Container JSON has no cross-repository inheritance, the profile and
its generated lockfile are synchronized into every participating repository.
Repository-specific setup belongs in one idempotent `scripts/dev/bootstrap.sh`.

The canonical synchronization tool is
`Insightpulse-ai/templates/scripts/sync-devcontainers`. It copies only
`devcontainer.json` and `devcontainer-lock.json`; repository owners review the
result in a focused PR.

## Approved profile map

| Profile | Repositories | Machine | Prebuild |
| --- | --- | --- | --- |
| `ms-stack` | `business-apps` | 4-core / 16 GB | no |
| `node-web` | `web`, `prismaconsulting` | 2-core / 8 GB | `web` from `main` |
| `python-agent` | `platform`, `mcp-gateway` | 2-core / 8 GB | no |
| `agent-runtime` | `agent-platform` | 2-core / 8 GB | no |
| `python-odoo-compose` | `odoo` | 4-core / 16 GB | `odoo` from `main` |
| `infra-azure` | `infra` | 2-core / 8 GB | no |
| `mixed-data` | `data-intelligence` | 2-core / 8 GB | no |
| `lightweight-docs` | `docs`, `.github`, `.github-private`, `templates`, `automations`, `api-samples` | 2-core / 4 GB | no |

The `Insightpulse-ai` workspace repository exposes four alternatives at exactly:

```text
.devcontainer/
├── ms-stack/devcontainer.json
├── agent-runtime/devcontainer.json
├── node-web/devcontainer.json
└── lightweight-docs/devcontainer.json
```

Codespaces discovers alternatives only one directory below `.devcontainer`.
Nested repository paths such as `agent-platform/.devcontainer` are not workspace
root alternatives.

## Reconciled repository inventory

| Status at 2026-07-14 baseline | Repositories |
| --- | --- |
| Root configuration present | `.github`, `templates`, `business-apps`, `web`, `platform`, `infra`, `docs`, `data-intelligence`, `agent-platform` |
| Root configuration required | `odoo`, `mcp-gateway`, `prismaconsulting`, `automations`, `api-samples`, `.github-private` |
| Root alternatives required | `Insightpulse-ai` |
| Deferred until initialized | `business-dev` |
| Codespaces-free policy requested | `design`, `accelerators-catalog`, `marketplace-publishing` |

Omitting a configuration does not enforce a Codespaces prohibition. The three
Codespaces-free repositories require explicit organization policy exclusion.
That policy could not be read at reconciliation time because the authenticated
principal lacks `admin:org`; their exclusion remains unverified.

The earlier inventory was incorrect in three material ways:

- `odoo` was marked complete but has no root configuration.
- `agent-platform` was described as documentation-only, but its current container
  and source require Python, Node, .NET, Azure CLI, and isolated Docker support.
- Profiles described here did not all exist in the reusable template catalog.

## Profile requirements

Every profile and synchronized repository configuration must:

1. Use an approved Microsoft Dev Container base image or approved
   `ghcr.io/insightpulse-ai/*` image, pinned to a multi-platform digest.
2. Resolve every Dev Container feature into `devcontainer-lock.json` and validate
   that the committed lockfile is current with Dev Container CLI `0.87.0`.
3. Keep forwarded ports private.
4. Contain no tenant credential, token, connection string, or production endpoint.
5. Run a present repository bootstrap without suppressing its exit status.
6. Pin third-party installers and global packages; do not use `latest`,
   `releases/latest`, or ignored installation failures.
7. Build in PR CI with read-only GitHub token permissions.
8. Run application-specific smoke assertions after the container build.

The reusable validation workflow is
`.github/workflows/devcontainer-validation.yml`. Repository-native workflows may
call it with the root or selected alternative configuration path.

## Prebuild policy

Prebuilds are enabled only where dependency/bootstrap cost justifies retained
images:

| Repository | Branch | Configuration | Required proof |
| --- | --- | --- | --- |
| `web` | `main` | root `node-web` | frozen install, build, and smoke check |
| `odoo` | `main` | root `python-odoo-compose` | compose build, addon validation, and boot smoke |

Prebuild configuration is repository-, branch-, and configuration-specific.
Creation remains approval-bound; no source PR claims it is enabled until settings
readback and a successful prebuild are attached.

## Organization policy target

The declared monthly cap remains USD 200; live billing readback was not available
in this remediation lane. Organization owners must enforce and prove through API
readback:

- maximum idle timeout of 30 minutes;
- 2-core machines normally, with 4-core exceptions only for `odoo` and
  `business-apps`;
- Microsoft Dev Container bases and approved `ghcr.io/insightpulse-ai/*` images;
- private forwarded ports by default;
- short stopped-Codespace retention;
- explicit exclusion of `design`, `accelerators-catalog`, and
  `marketplace-publishing`.

These settings are organization mutations and require owner approval. Source
configuration changes do not substitute for policy readback.

## Rollout gates

- [x] Inventory all twenty accessible source repositories.
- [x] Reconcile the profile map and current repository state.
- [ ] Merge the locked profile catalog and reusable validation workflow.
- [ ] Open and validate one repository-local synchronization PR per participant.
- [ ] Add the four workspace root alternatives.
- [ ] Prove bootstrap succeeds twice without unintended changes.
- [ ] Prove repository tests and smoke checks inside every enabled container.
- [ ] Configure and prove `web` and `odoo` prebuilds from `main`.
- [ ] Read back organization Codespaces policies and exclusions.
- [ ] Attach PR, CI, approval, and Azure Boards evidence to each child task.

No repository is classified clean from configuration presence alone.
