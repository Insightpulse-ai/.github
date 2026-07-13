---
name: azure-architect-role
description: Guide Azure solution-architecture work using the Microsoft Azure Well-Architected architect-role guidance. Use when Codex, Copilot, or Claude needs to frame a solution architect task, choose the right architecture artifact, define responsibilities and deliverables, structure tradeoff and ADR decisions, identify when to validate with a proof of concept, or review architecture work for missing business alignment, supportability, or forward-thinking design. Trigger on requests about architect responsibilities, architecture specifications, ADRs, PoCs, tradeoffs, supportability, business alignment, cloud design patterns, or Well-Architected architect workflow.
---

# Azure Architect Role

## Overview

Use this skill to turn broad architecture work into a disciplined architect
workflow grounded in Microsoft’s Well-Architected guidance. Keep the answer
focused on architect responsibilities, expected artifacts, decision quality, and
validation method rather than jumping straight into implementation.

## Start Here

Identify which architect responsibility the task belongs to.

- Use this skill when the task is to:
  - align technical strategy with business requirements
  - develop an architecture design specification
  - create or critique architecture diagrams
  - maintain an ADR
  - validate assumptions with a PoC
  - collaborate during implementation sequencing
  - support cost, health, or other modeling exercises
  - provide optimization recommendations
  - participate in audit or compliance reviews
  - assess feasibility or cost of change
- Use a narrower skill when the task is already specialized:
  - use `$azure-architecture-icons` for icon sourcing, diagram-type choice, and
    diagram-review rules
  - use repo-specific infra or app skills when the task moves from architecture
    method into concrete implementation

Load [`references/source-map.md`](./references/source-map.md) first.
Load [`references/architect-checklist.md`](./references/architect-checklist.md)
when the task needs a deliverable-by-deliverable checklist or review frame.

## Core Principles

- Be clear on business requirements before designing.
- Use an explicit decision-making framework and log decisions in ADRs.
- Apply cloud design patterns deliberately, not as decoration.
- Be forward-thinking and design for change without pretending the system is
  infinitely scalable.
- Design for supportability: provider support boundaries, operational
  visibility, and customer support needs.
- Stay hands-on and use evidence from experiments and PoCs.
- Collaborate with workload teams, platform teams, and reviewers instead of
  acting as an isolated design authority.
- Be methodical and repeatable in how decisions, tradeoffs, and artifacts are
  produced.

## Required Outputs By Default

Unless the user asks for something narrower, produce:

1. The business problem and constraint summary.
2. The architect responsibility currently in play.
3. The required artifact or next artifact:
   - specification
   - diagram set
   - ADR
   - PoC
   - modeling exercise
   - optimization recommendation
4. The key tradeoffs and accepted risks.
5. The validation path and who needs to review it.

## Route By Task

### Align with business requirements

- Clarify outcomes, constraints, budgets, timelines, compliance obligations,
  performance expectations, and growth plans before proposing architecture.
- If those are missing, say the design is premature and enumerate the missing
  decision inputs.

### Produce architecture specifications and diagrams

- Use the architect responsibilities page to justify the need for a structured
  specification packet.
- For diagram structure, types, and icon rules, hand off to
  `$azure-architecture-icons`.

### Make decisions and record ADRs

- Surface constraints, tradeoffs, reversibility, effort, and risk.
- Require a written ADR for consequential choices.
- Document rejected options and consequences, not just the winner.

### Decide when a PoC is required

- Ask for a PoC when the design contains high-risk, novel, or weakly evidenced
  assumptions.
- Use working code or an executable experiment to validate the assumption before
  treating the design as settled.

### Review supportability and future change

- Check provider-supported configurations, observability, operator workflows,
  and customer support friction.
- Flag deprecated components, preview-feature risk, regional expansion issues,
  and design cliffs.

### Support implementation and reviews

- Help sequence implementation work and renegotiate requirements when evidence
  shows the original plan is weak.
- Participate in audit, compliance, confidence, and change reviews with explicit
  cost-of-change and feasibility reasoning.

## Working Rules

- Cite the exact Microsoft source page for each architect responsibility you
  invoke.
- Do not present architecture as complete if business constraints are still
  vague.
- Do not treat a visually clean diagram as sufficient architecture evidence.
- Do not treat an ADR as complete if tradeoffs, rejected options, or
  consequences are omitted.
- Do not claim a design is validated without a PoC when the page’s criteria
  suggest one is needed.
- Keep architecture method separate from deployment execution and production
  change authority.

## Output Expectations

When answering, provide:

1. The responsibility area.
2. The missing inputs or confirmed inputs.
3. The artifact to produce or review.
4. The key tradeoffs and risks.
5. Whether a PoC is required.
6. The next review or collaboration checkpoint.
