---
name: microsoft-planner-graph
description: Use when working with Microsoft Planner via Microsoft Graph, including plan discovery, bucket/task lifecycle, assignment updates, labels/checklists, and progress reporting. Triggers: "microsoft planner", "planner graph", "graph planner", "planner tasks", "create planner task", "update planner task", "planner bucket", "planner plan", "planner automation", "planner reporting".
---

# Microsoft Planner + Graph

## Source Authority

- Microsoft Graph documentation:
  - `https://learn.microsoft.com/graph/api/resources/planner-overview`
  - `https://learn.microsoft.com/graph/api/resources/plannertask`
  - `https://learn.microsoft.com/graph/api/resources/plannerplan`
  - `https://learn.microsoft.com/graph/api/resources/plannerbucket`
  - `https://learn.microsoft.com/graph/api/resources/plannertaskdetails`
- Planner access and permissions documentation:
  - `https://learn.microsoft.com/graph/permissions-reference`

Treat Microsoft Graph docs as authoritative for endpoints, required permissions, payload shape, and ETag behavior.

## Authority And Safety Posture

This skill operates against Microsoft Planner through Microsoft Graph.

Default execution mode is delegated user context. Use delegated permissions for
normal human-driven Planner work so plan membership, group membership, and user
authorization remain the controlling boundary.

Application permissions are allowed only for approved automation lanes with:

- admin-consent evidence
- explicit tenant, group, plan, and bucket scope
- least-privilege permission mapping
- audit output before and after mutation
- dry-run support for all bulk changes

Do not assume Premium Planner plans are available through Microsoft Graph
Planner APIs. Treat Graph Planner support as basic-plan scope unless the target
API explicitly proves otherwise.

## Permission Policy

Use the least-privilege permission that satisfies the requested operation.

| Operation class | Preferred permission posture |
|---|---|
| Read tasks/plans in user context | Delegated `Tasks.Read` |
| Write tasks in user context | Delegated `Tasks.ReadWrite` |
| Read tasks/plans without signed-in user | Application `Tasks.Read.All`, only with approval |
| Write tasks without signed-in user | Application `Tasks.ReadWrite.All`, only with approval |

Do not escalate to `Group.ReadWrite.All` unless the requested workflow requires
group-level changes beyond Planner task operations.

## Use For

- finding plans, buckets, and tasks by group, title, or ownership
- creating tasks in a target bucket with assignment, due date, and priority
- moving tasks across buckets and updating progress (`notStarted`, `inProgress`, `completed`)
- editing task details (description, checklist, references, labels)
- building recurring reporting snapshots (overdue, due soon, owner workload)
- troubleshooting Graph planner operations that fail due to permissions or stale ETags

## Do Not Use For

- assuming Planner object IDs from display names without lookup
- writing updates without handling `@odata.etag`/`If-Match`
- broad writes when only read/reporting is needed
- destructive deletes without explicit user intent
- mixing Planner and non-Planner Graph resources in a single opaque step

## Required Context

Collect these before execution:

- tenant context and auth mode (delegated vs application)
- target scope: team/group, plan name, and optionally bucket name
- operation type: read/report, create, update, move, complete, delete
- identity mapping: user principal names to Graph user IDs
- success criteria: expected state after operation (exact fields)

## Workflow

1. Resolve scope and identity.

- confirm target group/team, plan, and bucket by lookup
- resolve assignees to Graph user IDs
- capture the exact operation intent before writes

2. Read current state before write.

- fetch current entity and retain current `@odata.etag`
- compare desired changes to current values
- skip no-op updates

3. Execute smallest possible change.

- create only required fields for new tasks
- patch only changed fields for updates
- for details/checklists/references, update the details endpoint separately when needed

4. Handle concurrency explicitly.

- include `If-Match` with latest ETag on updates/deletes
- if precondition fails, re-read and retry once with merged intent

5. Verify and report outcome.

- re-read changed resource(s)
- assert completion checks (see below)
- provide concise result summary with IDs and final state

## Mutation Policy

Before any write:

1. Resolve tenant, group, plan, bucket, task, and assignee IDs.
2. Read current state.
3. Capture `@odata.etag`.
4. Build a minimal patch body.
5. Send `If-Match` on `PATCH` or `DELETE`.
6. Re-read the changed resource.
7. Report before/after evidence.

For any mutation affecting more than one task, first produce a dry-run manifest:

- target task IDs
- current values
- proposed values
- endpoint/method per task
- required permissions
- expected conflict handling

Do not apply bulk changes unless an approval gate or explicit execution token is
present in the task context.

## Decision Rules

- If the user asks for reporting only, keep flow read-only.
- If plan/bucket names are ambiguous, list candidates and match deterministically.
- If auth permissions are insufficient, stop write actions and report required scopes.
- If assignment targets are missing in tenant lookup, do not create partial assignments silently.
- If request implies bulk changes, always generate a dry-run manifest first and execute only after an approval gate or explicit execution token.

## Conflict Handling

If Microsoft Graph returns `409` or `412`:

1. Re-read the latest task or task details object.
2. Compare latest state against intended patch.
3. Rebuild the minimal patch.
4. Retry only if the intended change is still valid and non-conflicting.
5. Otherwise stop and report the conflict.

Never retry blindly with stale ETags.

## Completion Checks

A run is complete only if all are true:

- target plan and bucket were resolved deterministically
- every write returned success and was re-read
- final fields match requested intent (title, bucket, assignees, dates, percent complete)
- ETag-safe update path was used for mutation operations
- summary includes what changed and any skipped/no-op items
- multi-task mutation runs include dry-run manifest evidence and approval/execution-token evidence

## Output Template

```markdown
Operation: <read|create|update|move|complete|delete|report>
Scope:
- Group/Team: <name/id>
- Plan: <name/id>
- Bucket: <name/id or n/a>

Actions:
- <action 1>
- <action 2>

Result:
- Successes: <count>
- Skipped (no-op): <count>
- Failures: <count>

Verification:
- <check 1: pass/fail>
- <check 2: pass/fail>

Follow-up:
- <required permission fix | retry candidate | none>
```

## Example Prompts

- "Find the Planner plan for Marketing Ops and list overdue tasks by assignee."
- "Create three Planner tasks in the Sprint bucket and assign them to Alice and Bob."
- "Move all in-progress tasks with due date passed into an Escalations bucket and post a summary."
- "Update task checklist and description for task ID <id> using Graph-safe ETag handling."
