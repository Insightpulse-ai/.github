# Azure Architect Role Source Map

Use this file to route architect-role questions to the narrowest Microsoft
source and to keep architect method separate from lower-level implementation
guidance.

## Primary Source

### Solution Architect's Responsibilities and Guiding Principles

- URL: <https://learn.microsoft.com/en-us/azure/well-architected/architect-role/fundamentals>
- Use for:
  - the architect's responsibilities checklist
  - guiding principles for architect behavior
  - when to require diagrams, ADRs, and PoCs
  - how to frame supportability, tradeoffs, and future change
- Preserve these facts:
  - architect work spans the full workload lifecycle
  - architects must align design to business requirements and constraints
  - decisions need explicit reasoning and ADR capture
  - high-risk assumptions should be validated with PoCs
  - architecture must design for supportability and change

## Adjacent Sources Mentioned By The Page

### Architecture design diagrams

- URL: <https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams>
- Use when the task is to choose a diagram type, improve a diagram, or define a
  diagram packet.
- In this repo, prefer using `$azure-architecture-icons` for this surface.

### Architecture design specification

- Follow the linked architect-role specification guidance from the fundamentals
  page when the user asks for the full design packet or specification structure.
- If the exact linked page is needed for implementation detail, browse it before
  making concrete claims.

### Architecture decision records

- Follow the linked ADR guidance from the fundamentals page when the user asks
  for ADR structure or expectations.
- If the exact linked page is needed for implementation detail, browse it before
  making concrete claims.

### Proof of concepts

- Follow the linked PoC guidance from the fundamentals page when the user asks
  how to validate risky assumptions.
- If the exact linked page is needed for implementation detail, browse it before
  making concrete claims.

## Decision Hints

- If the user is unclear on what an architect should deliver, start with the
  responsibilities checklist.
- If the user wants to know whether a decision is mature enough, ask whether
  risks, tradeoffs, and validation evidence exist.
- If the user is stuck between options, frame the answer as an ADR-quality
  decision with constraints, reversibility, and consequences.
- If the user wants to skip experimentation on a risky design, call for a PoC.
- If the user is really asking for diagram mechanics, hand off to
  `$azure-architecture-icons`.
