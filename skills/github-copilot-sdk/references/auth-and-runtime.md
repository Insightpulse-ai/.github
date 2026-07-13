# Auth And Runtime

This reference summarizes authentication choices and runtime caveats from the
upstream Copilot SDK docs.

## Authentication Modes

| Mode | Best For | Subscription Required | Key Notes |
| --- | --- | --- | --- |
| GitHub signed-in user | local development, desktop, interactive apps | Yes | uses stored `copilot` CLI OAuth credentials |
| OAuth GitHub App | SaaS and multi-user apps | Yes | pass user token explicitly and disable logged-in-user fallback |
| Environment variables | CI/CD, automation, server-side jobs | Yes | token picked up automatically |
| BYOK | enterprise-hosted models and direct provider billing | No | uses provider API keys, not GitHub auth |

## Environment Variable Priority

Upstream auth docs list these GitHub-token env vars in priority order:

1. `COPILOT_GITHUB_TOKEN`
2. `GH_TOKEN`
3. `GITHUB_TOKEN`

The broader auth priority in the docs is:

1. explicit `gitHubToken`
2. HMAC key via `CAPI_HMAC_KEY` or `COPILOT_HMAC_KEY`
3. direct API token via `GITHUB_COPILOT_API_TOKEN` with `COPILOT_API_URL`
4. env token chain
5. stored OAuth credentials from `copilot` CLI
6. GitHub CLI `gh auth` credentials

## Token Rules

Supported token types called out in the auth docs:

- `gho_` OAuth user access token
- `ghu_` GitHub App user access token
- `github_pat_` fine-grained PAT

Not supported in the upstream auth doc:

- `ghp_` classic PAT

## BYOK Rules

The upstream BYOK doc says:

- BYOK bypasses GitHub Copilot authentication.
- BYOK uses provider API keys.
- BYOK supports OpenAI-compatible endpoints, Azure-hosted models, Anthropic,
  Ollama, and Foundry Local through provider configuration.
- BYOK does not support Microsoft Entra ID, managed identities, or third-party
  identity providers.

For Azure-hosted BYOK examples, the docs show a provider block with:

- provider type
- base URL
- wire API mode such as `responses`
- API key from environment

## Runtime Shapes

| Runtime Shape | Use When | Caveat |
| --- | --- | --- |
| Bundled CLI | Node.js, Python, .NET defaults | simplest path for prototypes |
| Local CLI in PATH | Go, Rust, or explicit operator-managed installs | environment must have `copilot` available |
| External CLI server | shared or remote service layout | secure network boundary and auth become your responsibility |

## External Server Caveat

The getting-started guide warns that exposing a headless server on a non-loopback
address makes it reachable by anyone who can route to it. Treat external server
mode as a networked service, not just a local helper.

## MCP Runtime Decisions

The upstream MCP doc describes two MCP server types:

- local / stdio subprocess
- remote HTTP or SSE server

Use local MCP servers for local tools or file access. Use remote MCP servers
for shared services. In either case, review tool allowlists and credentials
explicitly.
