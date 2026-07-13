---
name: code-apps-mcscopilot
description: Use when adding the Microsoft Copilot Studio connector to a Power Apps code app, especially finding the connector connection ID, configuring agent invocation, using `ExecuteCopilotAsyncV2`, parsing agent responses, and validating the code app build before deployment. Triggers: "add mcscopilot", "Microsoft Copilot Studio connector", "ExecuteCopilotAsyncV2", "Power Apps code app Copilot Studio", "invoke Copilot Studio agent", "code app connector".
---

# Code Apps Microsoft Copilot Studio Connector

## Source Authority

- Official upstream skill:
  - `https://github.com/microsoft/power-platform-skills/blob/main/plugins/code-apps/skills/add-mcscopilot/SKILL.md`
- Official upstream plugin guidance:
  - `https://github.com/microsoft/power-platform-skills/blob/main/plugins/code-apps/AGENTS.md`

This skill preserves the workflow and operational caveats from the upstream
`add-mcscopilot` skill. Treat it as targeted workflow guidance for Power Apps
code apps, not as a general Copilot Studio integration guide for all surfaces.

## Use For

- add the Microsoft Copilot Studio connector to a Power Apps code app
- find or create the required connector connection
- wire a code app to invoke a Copilot Studio agent
- choose the correct connector operation for synchronous agent responses
- parse JSON-like agent responses safely
- validate the build before any deployment step

## Do Not Use For

- assuming this applies to model-driven apps, Power Pages, or canvas apps
- using deprecated or unreliable Copilot Studio connector endpoints
- deploying before the code app builds cleanly
- skipping user confirmation for agent identity and required operations

## Required Context

Collect these before proceeding:

- target Power Apps code app
- active environment and environment ID
- whether a Microsoft Copilot Studio connection already exists
- target Copilot Studio agent name
- required interaction pattern: prompt-only, structured JSON response, or other

## Workflow

1. Check project memory or local task context first.

- If the project uses a memory-bank or equivalent workflow log, read it before
  changing integration state.

2. Add the connector.

- Find the Microsoft Copilot Studio connection ID first.
- If none exists, direct the user to create one in the active environment’s
  Connections UI.
- Use the code-apps plugin’s normal connector-first CLI path.
- Then add the data source with:

```bash
npx power-apps add-data-source -a microsoftcopilotstudio -c <connection-id>
```

3. Confirm the agent prerequisites with the user.

- The agent must be published.
- The user must identify the agent name from the Copilot Studio connection
  string or equivalent channel metadata.

4. Use the correct operation.

- Prefer `ExecuteCopilotAsyncV2` for synchronous response retrieval.
- Do not default to older `execute` or `executeAsync` variants.

5. Parse responses deliberately.

- Agent responses may arrive as JSON strings inside the `responses` array.
- Parse before extracting fields.
- Keep connector access within generated code-app patterns rather than inventing
  direct HTTP fallbacks.

6. Build before deploy.

- Run the app build.
- Fix TypeScript errors first.
- Stop before deployment if build validation fails.

7. Record the integration state.

- Update the project memory or task record with connector status, agent name,
  configured operations, and build outcome.

## Decision Rules

- `ExecuteCopilotAsyncV2` is the preferred endpoint from the upstream skill
  because it reliably returns agent responses synchronously.
- `ExecuteCopilot` is fire-and-forget and should not be used when the app needs
  the response payload.
- `ExecuteCopilotAsync` should not be used because the upstream skill reports
  502 response-read errors.
- Conversation-turn polling flows are not the preferred integration path here.
- Response property casing may vary, so code should check multiple case forms
  when necessary.
- Follow the code-app plugin’s connector-first rule: no raw runtime HTTP path as
  a fallback.

## Output Template

```markdown
Target app: <name>
Environment: <id or url>
Connection state: <existing|needs creation>
Agent name: <name>
Preferred operation: ExecuteCopilotAsyncV2
Build gate:
- run `npm run build`
- fix TypeScript errors before deploy

Known caveats:
- responses may be JSON strings
- response casing may vary
```

## References

- `references/workflow-and-commands.md`
- `references/known-issues.md`
