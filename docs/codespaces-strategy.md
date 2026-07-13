# Insightpulse-ai Codespaces Strategy

> Org-wide devcontainer architecture. Owner: platform team.  
> Last updated: 2026-04-22

---

## Classification Matrix

| Class | Repos | Base Image | Machine | Prebuilds |
|---|---|---|---|---|
| `node-web` | web | `typescript-node:1-22-bookworm` | 2-core / 8 GB | ✅ Recommended |
| `python-odoo` | odoo | `python:1-3.12-bookworm` + DinD | 4-core / 16 GB | ✅ Recommended |
| `agent-runtime` | platform | `python:1-3.12-bookworm` + Azure CLI | 4-core / 8 GB | Optional |
| `infra-azure` | infra | `base:ubuntu-24.04` + Azure CLI + Bicep | 2-core / 8 GB | No |
| `mixed-platform` | data-intelligence | `typescript-node:1-22-bookworm` + Python | 2-core / 8 GB | No |
| `lightweight-docs` | docs, agent-platform | `base:ubuntu-24.04` | 2-core / 4 GB | No |
| `scaffold-yaml` | .github, templates | `base:ubuntu-24.04` | 2-core / 4 GB | No |
| ❌ No Codespace | accelerators-catalog, marketplace-publishing, design | — | — | — |

---

## Profile Rationale

### `node-web` — web

- **Why this image**: `typescript-node:1-22-bookworm` ships Node 22 LTS + TypeScript preinstalled. Vite 8 + React 19 build starts < 30s.
- **Why 2-core / 8 GB**: Vite HMR is single-threaded; 2 cores is sufficient. 8 GB handles TS type-checking + browser preview.
- **Ports**: 5173 (Vite dev, `openPreview`) + 4173 (Vite build preview).
- **postCreateCommand**: `pnpm install` only. No global tool installs beyond pnpm itself.
- **Prebuilds**: ✅ — `pnpm install` on a large lockfile can take 60–90s. Prebuild captures this.

### `python-odoo` — odoo

- **Why this image**: `python:1-3.12-bookworm` + DinD + docker compose for Postgres sidecar. Odoo 18 requires PG 15+.
- **Why 4-core / 16 GB**: Odoo + PG + OCA submodules = real RAM pressure. 16 GB avoids OOM during addon loading.
- **Ports**: 8069 (HTTP), 8072 (longpolling, silent), 5432 (PG, ignore).
- **DinD rationale**: Odoo dev depends on a live Postgres. Docker Compose is the least-friction approach inside Codespaces.
- **onCreateCommand**: Downloads yq directly (no snapd — snapd doesn't work in Codespaces containers). Installs `postgresql-client`.
- **postCreateCommand**: `git submodule update` + `pip install -e .[dev]`.
- **Prebuilds**: ✅ — submodule init + pip install is the longest setup step (2–4 min). Prebuild eliminates this.

### `agent-runtime` — platform

- **Why this image**: Python 3.12 + Azure CLI + AZD + Bicep. Platform repo is the MAF/agent-governance registry.
- **Why 4-core / 8 GB**: Reduced from original 16 GB — no DinD, no heavy background services. Python + Azure SDK fits in 8 GB.
- **DinD removed**: Platform repo has no Docker workloads. DinD added ~2 min to startup for no benefit.
- **postCreateCommand**: `pip install -e .[dev]` with graceful fallback if pyproject.toml not yet populated.
- **Prebuilds**: Optional — Azure auth requires interactive `az login`, so prebuilds don't give much startup advantage.

### `infra-azure` — infra

- **Why this image**: Lean `ubuntu-24.04` base with Azure CLI + Bicep feature. No Python/Node needed.
- **Why 2-core / 8 GB**: IaC editing is CPU-light. 2 cores sufficient for az cli calls and Bicep linting.
- **onCreateCommand**: Installs jq, curl, yq. All needed for AVM/policy YAML manipulation.
- **No prebuilds**: infra Codespaces are opened infrequently (deployment operations, not daily dev).

### `mixed-platform` — data-intelligence

- **Why this image**: `typescript-node:1-22-bookworm` with Python 3.12 feature. Repo has both `powerbi-visuals` (TS/pbiviz) and `databricks/notebooks` (Python).
- **Why 2-core / 8 GB**: Neither workload is memory-heavy in editor context. Databricks notebooks run remotely.
- **postCreateCommand**: Installs `powerbi-visuals-tools` globally. Python available for notebook editing.
- **No prebuilds**: Mixed workload, infrequent Codespace usage.

### `lightweight-docs` — docs, agent-platform

- **Why this image**: `ubuntu-24.04` base — zero runtime dependencies. Editing-only.
- **Why 2-core / 4 GB**: Markdown + YAML editing. Absolute minimum viable machine.
- **agent-platform note**: Repo is currently YAML/ADR-only. Upgrade to `agent-runtime` profile if Python runtime code lands.

### `scaffold-yaml` — .github, templates

- **Why this image**: Same as lightweight-docs. YAML schema validation + shellcheck only.
- **GitHub Actions schema**: YAML extension wired to `github-workflow.json` schema from SchemaStore.

---

## Shared Toolchain Standards

All devcontainers in this org:

1. Install `yq` via direct binary download (not snap — snap is incompatible with Codespaces).
2. Use `ghcr.io/devcontainers/features/github-cli:1` for `gh` CLI access.
3. Use `ghcr.io/devcontainers/features/common-utils:2` with zsh as default shell.
4. Include `github.copilot` + `github.copilot-chat` extensions.
5. Commit `devcontainer.json` to `.devcontainer/` (not root).
6. Do NOT include `docker-in-docker` unless the repo has a confirmed Docker Compose dependency.

---

## Prebuild Recommendations

| Repo | Prebuild | Trigger branch | Justification |
|---|---|---|---|
| web | ✅ | main | pnpm install on lockfile: ~90s |
| odoo | ✅ | main | submodule init + pip install: ~3 min |
| platform | Optional | main | pip install: ~45s (borderline) |
| infra | ❌ | — | apt-get fast enough |
| data-intelligence | ❌ | — | npm install: ~30s |
| all others | ❌ | — | No install steps |

---

## Rollout Plan

### Phase 1 — Highest value (implement now)

- [x] `web` — add `.devcontainer/devcontainer.json`
- [x] `odoo` — fix snapd, add pg-client, optimize
- [x] `infra` — add `.devcontainer/devcontainer.json`
- [x] `platform` — remove DinD, reduce memory, fix postCreate

### Phase 2 — Secondary value (implement now)

- [x] `data-intelligence` — add mixed-platform profile
- [x] `agent-platform` — add lightweight-docs profile
- [x] `docs` — fix postCreateCommand, switch to lean base image
- [x] `.github` — add scaffold-yaml profile
- [x] `templates` — add scaffold-yaml profile

### Phase 3 — Prebuild tuning and cleanup

- [ ] Enable Codespaces prebuilds for `web` and `odoo`
- [ ] Set prebuild retention to 2 versions
- [ ] Audit idle timeout — set 30 min for all repos
- [ ] Confirm `accelerators-catalog`, `marketplace-publishing`, `design` remain Codespace-free

---

## Cost Policy

| Profile | Machine | $/hr (approx) | Target monthly usage |
|---|---|---|---|
| lightweight-docs / scaffold-yaml | 2-core / 4 GB | ~$0.09 | Low |
| node-web / infra-azure / mixed-platform | 2-core / 8 GB | ~$0.18 | Medium |
| agent-runtime | 4-core / 8 GB | ~$0.36 | Low-Medium |
| python-odoo | 4-core / 16 GB | ~$0.54 | Low (dev only) |

Monthly budget cap: $200 (set in GitHub Enterprise billing).

---

## What Was Explicitly Excluded

- `accelerators-catalog` — pure YAML index, no IDE benefit from Codespace
- `marketplace-publishing` — pure governance YAML, no IDE benefit
- `design` — markdown-only, no toolchain dependency
- Docker-in-Docker everywhere — only `odoo` qualifies
- Heavy background services (DBs, message queues) — only Odoo's Postgres via Docker Compose
