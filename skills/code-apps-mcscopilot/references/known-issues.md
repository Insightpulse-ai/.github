# Known Issues

This reference captures the endpoint and response caveats from the upstream
`add-mcscopilot` skill.

## Endpoint Guidance

### Use

- `ExecuteCopilotAsyncV2`

The upstream skill says this is the only endpoint that reliably returns agent
responses synchronously in this workflow.

### Avoid

- `ExecuteCopilot` (`/execute`)
- `ExecuteCopilotAsync` (`/executeAsync`)
- conversation-turn polling via `/conversations/{ConversationId}` as the primary
  response path

## Why To Avoid The Older Paths

According to the upstream skill:

- `ExecuteCopilot` is fire-and-forget and only returns a conversation ID
- `ExecuteCopilotAsync` can return 502 "Cannot read server response" errors
- conversation-turn polling depends on the non-preferred execution path

## Response-Shape Caveats

The upstream skill warns:

- response casing can vary
- check for variants such as `conversationId`, `ConversationId`, and
  `conversationID`

## Practical Handling Rules

- Parse `responses[0]` as JSON only after confirming it exists.
- Guard for malformed JSON.
- Normalize response property names before downstream use if the connector
  output is inconsistent.
- Stop at build validation if integration code introduces TypeScript errors.
