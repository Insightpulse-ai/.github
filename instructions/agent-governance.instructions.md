---
applyTo: ".github/agents/**,.github/skills/**,.github/instructions/**,.github/copilot-instructions.md"
---

# Agent Governance Instructions

## Source Policy

- Use Awesome Copilot as reviewed pattern material, not as a bulk dependency.
- Do not vendor the full `github/awesome-copilot` repository.
- Any copied or adapted third-party agent, skill, workflow, hook, or plugin must be reviewed, narrowed, source-attributed, and scoped.

## Safety

- Do not preapprove shell or network execution in skills unless reviewed.
- Do not introduce write-capable MCP tools without an approval model.
- Keep broad doctrine in instructions and task-specific procedures in skills.
- Keep skills scoped to relevant project paths.
- Do not commit secrets, credentials, billing IDs, tenant IDs, customer data, or provider keys.
