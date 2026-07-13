# Skills Vs Instructions

This reference summarizes the distinction the Visual Studio blog makes between
custom instructions, agent skills, and MCP tools.

## Custom Instructions

The post uses `.github/copilot-instructions.md` as the example path for custom
instructions.

Use custom instructions for:

- broad, always-on guidance
- coding style rules
- general conventions and preferences

Examples from the post include:

- use tabs, not spaces
- prefer async/await over callbacks
- use PascalCase for public methods

## Agent Skills

Use agent skills for:

- task-specific workflows
- templates
- multi-step procedures
- context-specific guidance that should activate only when relevant

Examples from the post include:

- creating a GitHub issue with a required template and specific fields
- workflows like build pipelines or boilerplate generation

## MCP Tools

The blog says MCP tools complement skills rather than replace them.

- a skill can describe how to handle a task
- an MCP tool provides the capability to execute it

Use MCP when the assistant must interact with external services or APIs.

## Decision Matrix

| Mechanism | Scope | Best For |
| --- | --- | --- |
| Custom instructions | always active | conventions, defaults, coding style |
| Agent skills | activated per task | workflows, templates, multi-step procedures |
| MCP tools | execution capability | external systems, APIs, tools |

## Practical Rule

If the guidance should apply in every chat, put it in custom instructions.
If it only matters for a specific workflow, put it in a skill.
If the assistant must do something outside the model, add or use MCP tools.
