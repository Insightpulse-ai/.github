---
name: acquire-codebase-knowledge
description: Map and document an existing repository from verifiable source evidence only. Use when asked to onboard to a repo, map a codebase, document architecture, or create codebase docs.
---

# Acquire Codebase Knowledge

Source pattern: `github/awesome-copilot/skills/acquire-codebase-knowledge`.
Local posture: adapted, narrowed, and repo-policy governed. Do not bulk-vendor
`github/awesome-copilot`.

Use this skill when the user asks for repository-level discovery, onboarding, or
architecture documentation. Do not use it for narrow feature work or bug fixes.

## Output Contract

Create or update exactly these files under the target repo's `docs/codebase/`:

- `STACK.md`
- `STRUCTURE.md`
- `ARCHITECTURE.md`
- `CONVENTIONS.md`
- `INTEGRATIONS.md`
- `TESTING.md`
- `CONCERNS.md`

Rules:

- Every claim must cite concrete evidence paths or terminal output.
- Unknowns use `[TODO]`.
- Intent-dependent decisions use `[ASK USER]`.
- Do not read `.env`, `.env.*`, credential, private-key, certificate, or secret
  files.
- Do not document generated output as source convention.
- Keep repo-local `AGENTS.md`, SSOT, specs, and validation gates above upstream
  examples.

## Workflow

From the target repo root:

```bash
python3 skills/acquire-codebase-knowledge/scripts/scan.py --output docs/codebase/.codebase-scan.txt
```

Then:

1. Read repo instructions: `AGENTS.md`, `CODEX.md`, `CLAUDE.md`, `.github/copilot-instructions.md` when present.
2. Read intent documents: `README*`, `docs/**`, `spec/**`, `ssot/**`, `architecture/**`, bounded to the task.
3. Use the scan output to populate the seven required docs.
4. Separate actual source evidence from intended architecture.
5. List every `[ASK USER]` item in the final response.

## Return

1. Files created or updated
2. Most important architecture facts with evidence paths
3. Intent vs reality divergences
4. Numbered `[ASK USER]` questions
5. Validation commands run
