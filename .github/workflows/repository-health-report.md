---
on:
  workflow_dispatch:
permissions:
  contents: read
  issues: read
  pull-requests: read
tools:
  github:
---

# Repository Health Evidence Report

This is a technical-preview, read-only candidate.

Analyze the default branch and recent repository activity. Produce a concise
report in the workflow run output only.

Check:

- whether repository-local CODEOWNERS and SECURITY.md files exist and are useful;
- external action and reusable-workflow references that are not full commit SHAs;
- dependency update and dependency-risk review coverage;
- recent pull request and CI failure patterns;
- documentation drift; and
- the five highest-value reviewable next actions.

Never create or modify an issue, comment, label, file, branch, commit, pull
request, review, release, deployment, workflow run, or repository setting.
Never request, read, print, or infer secrets or protected business data.
Stop if the task would require write permission, external network access, or
production-system access.
