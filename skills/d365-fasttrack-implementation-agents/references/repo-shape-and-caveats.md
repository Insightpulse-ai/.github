# Repo Shape And Caveats

This reference captures the README-level shape and caveats for the
`Implementation Agents` folder in
`microsoft/Dynamics-365-FastTrack-Implementation-Assets`.

## Directory Shape

Top-level folders listed in the source:

- `Release Planner/`
- `Trace Parser/`

The folder README frames the area as `Implementation Agents`.

## Positioning

The README describes these assets as:

- implementation agents that accelerate Dynamics 365 project delivery
- tools for release planning, performance diagnostics, and implementation
  lifecycle tasks
- assets aimed at implementation teams, FastTrack solution architects, support
  engineers, and partner consultants
- cross-functional agents that can be used across multiple Dynamics 365 modules
  and deployment scenarios

## Licensing Requirements

The README lists these prerequisites:

- Dynamics 365 Finance, Supply Chain Management, or Commerce license
- Microsoft Copilot Studio
- Copilot Studio Credits Capacity

Treat these as required prerequisites from the upstream source, not proof that
the current environment already satisfies them.

## Access And Documentation Signals

- The README points to Microsoft Learn for fuller documentation on
  implementation agent templates.
- The README also points to a request-access form for teams interested in the
  templates.

If the user asks whether the templates are currently open, downloadable, or
generally available, verify that against current Microsoft sources.

## Critical Caveat

Preserve this posture in any summary or recommendation:

- the repository contains sample/reference code only
- it is provided as-is for educational and demonstration purposes
- Microsoft does not operate these agents or customer deployments built from
  them
- customers are responsible for deployment, operations, and management
- the code is not production-ready and carries no guarantees of availability,
  reliability, or support

## Local Adaptation Rule

Use this upstream as:

- a reference for architecture shape
- a source for naming and component boundaries
- a prompt for repo-local skill creation or evaluation notes

Do not use it as:

- direct proof of production readiness
- authority to bypass local security, approval, or deployment policy
- justification for copying upstream code into governed surfaces
