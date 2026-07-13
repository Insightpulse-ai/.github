---
name: github-copilot-sdk
description: Use when building or reviewing apps that embed the GitHub Copilot SDK, especially `CopilotClient`, session lifecycle, streaming, custom tools, MCP server integration, CLI server mode, or BYOK provider setup across Node.js, Python, Go, .NET, Java, and Rust. Triggers: "copilot sdk", "github copilot sdk", "CopilotClient", "createSession", "sendAndWait", "BYOK", "MCP server", "copilot cli server".
---

# GitHub Copilot SDK

## Source Authority

- Official repository:
  - `https://github.com/github/copilot-sdk`
- Official repo docs used for this skill:
  - `README.md`
  - `docs/getting-started.md`
  - `docs/auth/authenticate.md`
  - `docs/auth/byok.md`
  - `docs/features/mcp.md`

Treat the upstream repo docs as the primary authority for API shape and setup.
If the user asks for the latest package behavior or preview status, verify
against the current upstream docs before claiming it as current truth.

## Use For

- embed Copilot’s agent runtime into an app or service
- choose the right SDK language and installation path
- set up authentication for interactive, OAuth-app, CI, or BYOK scenarios
- create and manage Copilot sessions
- add streaming output, custom tools, and MCP server integrations
- decide when to use the local CLI binary, bundled CLI, or external server mode

## Do Not Use For

- assuming the Copilot SDK is the same as a direct OpenAI or Azure OpenAI SDK
- assuming BYOK supports Microsoft Entra ID or managed identities
- assuming `GITHUB_TOKEN` from any environment is automatically the right token
  for every deployment
- mixing unreviewed tool or MCP access into production-sensitive flows
- claiming GA or long-term stability for preview-only features without checking

## Required Context

Collect these before giving implementation guidance:

- target language: Node.js, Python, Go, .NET, Java, or Rust
- auth mode: logged-in user, OAuth GitHub App, env token, or BYOK
- runtime target: local CLI process, bundled CLI, or external CLI server
- whether the app needs streaming, custom tools, MCP servers, or plain chat
- whether the task is interactive, CI/automation, or multi-user SaaS

## Workflow

1. Pick the language and runtime shape.

- Use `references/core-patterns.md` for package names and CLI bundling rules.
- Node.js, Python, and .NET bundle the Copilot CLI automatically.
- Go and Rust need manual CLI installation or explicit app-level bundling.

2. Choose authentication before code structure.

- Use `references/auth-and-runtime.md`.
- Default interactive flow: logged-in GitHub user via `copilot` CLI creds.
- Multi-user web app: OAuth GitHub App token passed explicitly.
- CI/server automation: env token.
- No Copilot subscription or enterprise-hosted models: BYOK.

3. Start with the minimal session lifecycle.

- create a client
- start the client if the language requires it
- create a session with model and permission policy
- send a prompt
- wait for or stream the response
- disconnect or stop cleanly

4. Add capabilities incrementally.

- first `sendAndWait` / `send_and_wait`
- then streaming
- then custom tools
- then MCP servers only when external tools are actually required

5. Preserve operational boundaries.

- keep tokens in environment or application secret stores
- treat tool invocation and MCP access as privileged execution surfaces
- do not approve all permissions in production unless the user explicitly wants
  that tradeoff

## Decision Rules

- A GitHub Copilot subscription is required unless the user is using BYOK.
- BYOK uses provider API keys and bypasses GitHub Copilot auth.
- BYOK does not support Microsoft Entra ID, managed identity, or third-party
  identity providers according to the upstream docs.
- Prefer `COPILOT_GITHUB_TOKEN` over generic env names when you control the
  environment.
- Prefer OAuth user tokens or fine-grained PATs over deprecated classic PATs.
- For the first working prototype, get a plain session working before adding
  tools or MCP.

## Output Template

```markdown
Language: <nodejs|python|go|dotnet|java|rust>
Auth mode: <logged-in user|oauth app|env token|byok>
Runtime shape: <bundled CLI|local CLI in PATH|external CLI server>
Core flow:
- <step>
- <step>

Capability add-ons:
- streaming: <yes/no>
- custom tools: <yes/no>
- MCP servers: <yes/no>

Operational caveats:
- <caveat>
```

## References

- `references/core-patterns.md`
- `references/auth-and-runtime.md`
