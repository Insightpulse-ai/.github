# Genpage Workflow

This reference summarizes the `/genpage` workflow from the upstream
`plugins/model-apps/README.md`.

## What The Plugin Does

The upstream README describes the plugin as:

- building and deploying generative pages for model-driven Power Apps
- covering the full workflow from prerequisite validation to browser
  verification

## Single Skill Surface

The plugin README says it provides a single skill covering the full lifecycle:

- `/genpage`

It can be invoked directly or triggered by prompts about building data grids,
dashboards, CRUD pages, or other genux pages for model-driven apps.

## Workflow Stages

The upstream README lists these stages:

1. validate prerequisites
2. authenticate
3. gather requirements
4. generate schema
5. generate code
6. deploy
7. verify

## Stage Details

### 1. Validate Prerequisites

- check Node.js
- check PAC CLI version

### 2. Authenticate

- verify PAC CLI authentication
- verify selected environment

### 3. Gather Requirements

- page type
- data source
- specific features

### 4. Generate Schema

The README calls out:

- `pac model genpage generate-types`

Use this for Dataverse entity pages before generating the component.

### 5. Generate Code

The README says the plugin produces:

- a complete single-file `.tsx` component

### 6. Deploy

The README calls out:

- `pac model genpage upload`

Use this to upload the page to the selected app only after confirming auth,
environment, and target app.

### 7. Verify

The README says the plugin can:

- optionally open the page in Playwright for interactive testing

## Trigger Examples From The README

Representative prompt shapes documented upstream:

- build a data grid page
- build a sortable dashboard with charts
- display account records with sorting and filtering
- generate a CRUD page for custom entities
- add a page showing opportunity records as cards

Use these as request classifiers, not as production acceptance criteria.
