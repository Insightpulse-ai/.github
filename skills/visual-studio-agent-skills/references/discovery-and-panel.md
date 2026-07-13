# Discovery And Panel

This reference summarizes the Visual Studio skill discovery behavior and Skills
panel workflow from the May 13, 2026 Visual Studio Blog post.

## What Visual Studio Supports

The post says Visual Studio supports Agent Skills as reusable instruction sets
that teach Copilot agents how to handle specific tasks such as:

- running a build pipeline
- generating boilerplate
- following team coding standards

## Skills Panel

The post describes a dedicated Skills panel in Copilot Chat where users can:

- view discovered skills
- create a new skill
- edit a skill’s `SKILL.md`
- open the skill directory on disk
- search skills by name or keyword
- see diagnostics for skill configuration errors

## Guided Skill Creation

The post says:

- the create-skill flow is available from the tools icon in Copilot Chat
- users choose a destination: global or solution-level
- users choose a skill name
- Visual Studio generates a skill template
- Copilot Agent mode can help fill it in

Status caveat from the source:

- on May 13, 2026 this guided flow was only available in the Insiders channel
  and was said to be coming to Release soon

## Manual Skill Creation

The post gives a manual pattern:

1. create a skill directory
2. add a `SKILL.md`
3. optionally include scripts, templates, or examples

It shows repo-local layout under:

```text
.github/
  skills/
    github-issues/
      SKILL.md
      templates/
        bug-report.md
    code-review/
      SKILL.md
      checklist.md
```

## Discovery Paths

The blog explicitly lists these auto-discovery locations.

### Solution / Shared

- `.github/skills/`
- `.claude/skills/`
- `.agents/skills/`

### Global / Personal

- `~/.copilot/skills/`
- `~/.claude/skills/`
- `~/.agents/skills/`

## Practical Implication For This Repo

This repo already uses `.github/skills/`, which matches one of the Visual
Studio-discovered solution skill paths from the source.
