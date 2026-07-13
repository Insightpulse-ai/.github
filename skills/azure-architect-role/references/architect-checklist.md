# Architect Responsibilities Checklist

Use this checklist when the task is to review an architecture work product or
decide what artifact comes next.

Primary source:
<https://learn.microsoft.com/en-us/azure/well-architected/architect-role/fundamentals>

## Deliverables Checklist

Check whether the work covers:

1. Business alignment:
   - clear outcomes
   - constraints
   - budgets
   - timelines
   - compliance expectations
   - performance expectations
   - growth plans
2. Architecture design specification:
   - functional requirements
   - nonfunctional requirements
   - routine, ad hoc, and emergency operations
3. Diagram set:
   - broad overview
   - detailed dimensions such as network and identity
4. ADRs:
   - context
   - justification
   - consequences
   - rejected options
5. PoC coverage for critical assumptions
6. Collaboration during implementation sequencing
7. Modeling exercises:
   - cost
   - health
   - other contextual concerns
8. Optimization recommendations from observation and change
9. Audit, compliance, or confidence review participation
10. Change review consultation:

- cost of change
- feasibility

## Principle Checks

Review the work against these principles:

- business requirements are explicit
- decisions follow a deliberate framework
- relevant cloud design patterns are applied
- future change is anticipated
- supportability is designed in
- the architect has evidence, not just abstractions
- collaboration points are clear
- the process is repeatable and methodical

## Escalation Triggers

Pause and call out risk when:

- business constraints are still vague
- no ADR exists for a consequential decision
- no PoC exists for a risky or novel element
- supportability is missing from the design
- the design assumes deprecated or preview components without explicit risk
- future scale or regional expansion is ignored
