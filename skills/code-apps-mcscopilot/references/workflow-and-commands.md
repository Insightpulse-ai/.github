# Workflow And Commands

This reference summarizes the upstream `add-mcscopilot` skill workflow.

## Upstream Workflow Shape

The source presents this flow:

1. check memory bank
2. add connector
3. configure
4. build
5. update memory bank

## Connector Addition

The upstream skill says to find the Microsoft Copilot Studio connection ID
first. If none exists, the user should create one in the environment-specific
Connections UI.

Then add the connector with:

```bash
npx power-apps add-data-source -a microsoftcopilotstudio -c <connection-id>
```

## Agent Setup Prerequisites

The upstream skill says the user must complete manual Copilot Studio steps:

- publish the agent
- retrieve the agent name from the connection string URL or equivalent channel
  metadata

## Preferred Invocation Operation

The upstream skill recommends:

- `ExecuteCopilotAsyncV2`

It describes this as the operation that reliably returns agent responses
synchronously.

Example shape from the source:

```ts
const result = await MicrosoftCopilotStudioService.ExecuteCopilotAsyncV2({
  message: "Your prompt or data here",
  notificationUrl: "https://notificationurlplaceholder"
});
```

The source notes:

- `notificationUrl` is required by the API even if effectively unused in this
  pattern
- result fields include response content, conversation ID, last response, and
  completion state

## Response Parsing

The upstream skill warns that responses often come back as JSON strings inside
the `responses` array. Parse them before extracting specific fields.

## Build Gate

The source explicitly says to run:

```bash
npm run build
```

Fix TypeScript errors before proceeding, and do not deploy yet.

## Project-State Recording

The upstream skill finishes by updating project memory with:

- connector added
- agent name configured
- configured operations
- build status
