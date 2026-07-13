# Install And Trust

This reference focuses on prerequisites, tool permissions, and adaptation
boundaries from the upstream README.

## Core Dependency

The quick installer explicitly manages `pac` CLI. Treat `pac` as a baseline
dependency for this marketplace.

## Tooling Surfaces

The upstream README says plugins may invoke:

- file edits
- shell commands
- MCP servers

This means plugin usage is not just passive prompt guidance. It can perform
real work on the local machine or connected tooling surfaces.

## Upstream Permission Examples

The README gives examples for reducing approval prompts:

### Claude Code

- `acceptEdits` mode
- allowlisted shell commands such as `npm`, `git`, and `pac`
- or full bypass with `--dangerously-skip-permissions`

### GitHub Copilot CLI

- allowlisted tools such as `write`, `shell(npm run build)`, and `shell(pac *)`
- or broad allowance with `--allow-all-tools`
- optional deny rules for dangerous shell commands

## Local Trust Rules

- Treat upstream auto-approval examples as operational convenience, not a local
  default.
- Prefer narrow allowlists over blanket allow-all modes.
- Review PAC, shell, and deployment commands against repo-local ALM policy.
- Do not enable broad tool access in untrusted repos or environments.

## Adaptation Rules

Use the upstream directly when:

- the user wants Microsoft’s plugin packaging and install flow
- the environment is an approved dev sandbox
- the team explicitly wants Claude or Copilot plugin runtime integration

Translate into local skills when:

- the team only needs the workflow knowledge, not the runtime marketplace
- repo-local approvals or boundaries differ from upstream assumptions
- only one narrow capability needs to be preserved

Use a hybrid approach when:

- the team wants one upstream plugin installed
- but also wants repo-local wrapper guidance, prompts, or guardrails

## Practical Recommendation Pattern

1. choose one plugin lane
2. confirm `pac` and runtime availability
3. use manual install first
4. allow only required tools
5. widen access only after the workflow is understood
