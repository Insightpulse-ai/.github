# AGENTS.md Base Standard

Use this as the base for repo-local `AGENTS.md` files. The owning repository
must add its own source-of-truth files, validation commands, and release gates.

## Authority Order

1. Azure Boards work item acceptance criteria.
2. Repo-local `spec/**`.
3. Repo-local `AGENTS.md`, `CLAUDE.md`, and architecture docs.
4. Repo-local `ssot/**`.
5. Existing tests and implementation.

## Operating Rules

- Inspect source-of-truth files before editing.
- Run agents from the target repository root.
- Keep diffs focused and minimal.
- Do not add secrets, tokens, credentials, tenant IDs, or machine-specific paths.
- Do not weaken workflows, branch protection, RBAC, approval gates, or policy.
- Do not deploy, publish, submit, bill, meter, or mutate production unless the
  task explicitly authorizes the exact action and approval evidence exists.
- Do not claim readiness without deterministic evidence.

## Required Repo Sections

Every active delivery repo should define:

- `Purpose`
- `Ownership`
- `Source of Truth`
- `Allowed Agent Actions`
- `Forbidden Actions`
- `Validation`
- `Release Evidence`
- `Dirty Worktree Rule`

## Universal Hard Stops

- No Partner Center submission without explicit approval.
- No production Dataverse, D365 F&O, Odoo, or database mutation without signed
  approval and release evidence.
- No autonomous posting, payment, reimbursement, filing, deletion, approval, or
  self-approval.
- No broad MCP wildcard tool grants for production-bound agents.
- No Default Solution delivery for Power Platform lanes.

## Output Requirement

Implementation work must end with changed files, validation run, failures or
risks, and release-readiness impact.
