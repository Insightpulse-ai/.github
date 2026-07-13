---
name: agent-supply-chain
description: Generate and verify source integrity manifests for local agent skills, plugins, MCP tools, and Copilot customization packages.
---

# Agent Supply Chain

Source pattern: `github/awesome-copilot/skills/agent-supply-chain`.
Local posture: adapted, narrowed, and repo-policy governed. Do not bulk-vendor
`github/awesome-copilot`.

Use this skill when asked to verify plugin integrity, generate an integrity
manifest, audit agent dependency pinning, or prepare an agent/plugin for
promotion.

## Scope

Allowed targets:

- this repository's `skills/**`, `agents/**`, and `instructions/**` catalogs
- an owning repository's `.github/skills/**`, `.github/agents/**`, and
  `.github/instructions/**`
- local MCP/plugin packages in an owning repo

Do not hash or read:

- `.env`, `.env.*`, credentials, private keys, certificates, tokens, or secrets
- `node_modules`, `.venv`, build output, caches, or generated artifacts
- customer data or tenant-specific exports

## Commands

Generate a manifest:

```bash
python3 skills/agent-supply-chain/scripts/integrity.py generate /path/to/agent-or-skill
```

Verify a manifest:

```bash
python3 skills/agent-supply-chain/scripts/integrity.py verify /path/to/agent-or-skill
```

Audit dependency pinning:

```bash
python3 skills/agent-supply-chain/scripts/integrity.py audit-deps /path/to/agent-or-skill
```

## Promotion Rule

A local agent, skill, plugin, or MCP package is promotable only when:

- `INTEGRITY.json` exists
- `verify` passes
- dependency audit has no `HIGH` findings
- required docs/manifests are present
- repo-local approval and mutation gates remain unchanged

## Return

1. Manifest path and chain hash
2. Verification status
3. Missing, modified, or untracked files
4. Dependency pinning findings
5. Promotion status
