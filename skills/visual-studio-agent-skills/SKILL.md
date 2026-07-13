---
name: visual-studio-agent-skills
description: Use when explaining, designing, or documenting how Agent Skills work in Visual Studio, especially skill creation from the Skills panel, supported discovery paths, solution versus global skill locations, the relationship between Agent Skills and `.github/copilot-instructions.md`, and how skills complement MCP tools. Triggers: "Visual Studio agent skills", "skills panel", "copilot-instructions.md", "agent skills in visual studio", "global skill", "solution skill".
---

# Visual Studio Agent Skills

## Source Authority

- Microsoft Visual Studio Blog post:
  - `https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/`
- Published date from the source:
  - May 13, 2026

Treat this source as Visual Studio product guidance for agent-skill authoring and
discovery. If the user asks whether a feature is in GA or currently shipped in a
specific Visual Studio channel, re-verify current product status.

## Use For

- explain how Visual Studio discovers and manages agent skills
- document where to place solution-level and global skills
- clarify when to use Agent Skills versus custom instructions
- explain the Skills panel and its create/edit/open flows
- align repo-local skill placement with Visual Studio-compatible discovery paths

## Do Not Use For

- assuming all described features are already in the stable release channel
- replacing repo-local policy with IDE convenience behavior
- treating custom instructions and skills as interchangeable
- assuming MCP tools are replaced by skills

## Required Context

Collect these before answering:

- whether the user is asking about Visual Studio Insiders or stable release
- whether the skill is meant to be shared in-repo or kept personal
- whether the need is always-on guidance or task-specific workflow guidance
- whether the workflow also depends on MCP tools

## Workflow

1. Decide the storage scope.

- solution/shared skill: repo-local skill directories
- global/personal skill: user-profile skill directories

2. Use Visual Studio-compatible discovery paths.

- solution/shared:
  - `.github/skills/`
  - `.claude/skills/`
  - `.agents/skills/`
- global/personal:
  - `~/.copilot/skills/`
  - `~/.claude/skills/`
  - `~/.agents/skills/`

3. Choose the authoring path.

- Visual Studio Skills panel create flow
- or manual creation of a skill directory with `SKILL.md`

4. Separate skill types correctly.

- custom instructions for broad, always-on behavior
- agent skills for task-specific, dynamically loaded workflows
- MCP tools for execution capability against external systems

5. Preserve observability.

- active skills should surface in the chat window
- configuration errors should be treated as diagnostics to fix, not ignored

## Decision Rules

- Use custom instructions for rules that should apply to every interaction.
- Use agent skills for workflows, templates, and multi-step procedures.
- Use MCP tools when the assistant needs to execute or access external systems.
- A skill can describe the workflow while MCP provides the execution surface.
- The blog states that the guided skill-creation flow was only in the Insiders
  channel on May 13, 2026 and would come to Release later; do not overstate
  stable-channel availability without rechecking.

## Output Template

```markdown
Visual Studio channel: <insiders|release|unknown>
Skill scope: <solution|global>
Recommended path: <directory>
Use skills for:
- <task-specific workflow>

Use custom instructions for:
- <always-on rule>

Use MCP when:
- <external execution need>
```

## References

- `references/discovery-and-panel.md`
- `references/skills-vs-instructions.md`
