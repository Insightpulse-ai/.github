# Core Patterns

This reference summarizes the upstream `github/copilot-sdk` repo structure and
the basic implementation flow.

## SDK Matrix

| Language | Package / Install | CLI Bundled by Default | Notes |
| --- | --- | --- | --- |
| Node.js / TypeScript | `npm install @github/copilot-sdk` | Yes | good default for JS/TS apps |
| Python | `pip install github-copilot-sdk` | Yes | async-first examples in upstream docs |
| Go | `go get github.com/github/copilot-sdk/go` | No | requires CLI in PATH unless using app-level bundling |
| .NET | `dotnet add package GitHub.Copilot.SDK` | Yes | uses `await using` patterns in docs |
| Java | `com.github:copilot-sdk-java` | not stated as bundled in repo README | check upstream README for exact setup |
| Rust | `cargo add github-copilot-sdk` | No | upstream repo marks Rust SDK as technical preview |

## Architecture

Upstream README describes the runtime like this:

- your application
- SDK client
- JSON-RPC
- Copilot CLI in server mode

The SDK handles CLI process lifecycle for common cases. It can also connect to
an external CLI server.

## Minimal Flow

1. Install the SDK for the chosen language.
2. Ensure the CLI is available if the language does not bundle it.
3. Create the client.
4. Start the client if required by that language’s SDK.
5. Create a session with a model.
6. Send a prompt.
7. Read the response.
8. Stop or disconnect cleanly.

## Common Lifecycle Shapes

### Node.js / TypeScript

```ts
import { CopilotClient } from "@github/copilot-sdk";

const client = new CopilotClient();
const session = await client.createSession({ model: "gpt-4.1" });
const response = await session.sendAndWait({ prompt: "What is 2 + 2?" });
console.log(response?.data.content);
await client.stop();
```

### Python

```python
import asyncio
from copilot import CopilotClient
from copilot.session import PermissionHandler

async def main():
    client = CopilotClient()
    await client.start()
    session = await client.create_session(
        on_permission_request=PermissionHandler.approve_all,
        model="gpt-4.1",
    )
    response = await session.send_and_wait("What is 2 + 2?")
    print(response.data.content)
    await client.stop()

asyncio.run(main())
```

### Go

```go
ctx := context.Background()
client := copilot.NewClient(nil)
if err := client.Start(ctx); err != nil {
    log.Fatal(err)
}
defer client.Stop()

session, err := client.CreateSession(ctx, &copilot.SessionConfig{Model: "gpt-4.1"})
if err != nil {
    log.Fatal(err)
}

response, err := session.SendAndWait(ctx, copilot.MessageOptions{Prompt: "What is 2 + 2?"})
if err != nil {
    log.Fatal(err)
}
```

## Streaming

Use streaming after the plain request path works.

The upstream getting-started guide shows:

- `streaming: true` in Node.js / TypeScript
- `streaming=True` in Python
- `Streaming: true` in Go
- equivalent session config fields in .NET and Rust

Streaming is event-driven. The app listens for delta events and typically ends
output on `session.idle`.

## Tools and MCP

Capability progression from the upstream docs:

1. basic request / response
2. streaming
3. custom tools
4. MCP servers

Use custom tools when the app only needs its own in-process code. Use MCP when
the assistant must call out to external tool servers or shared services.
