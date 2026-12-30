# Spec Delta

## Purpose

Gives Jakey a real, persistent browser he can use like a user, with CAPTCHA handling and human handoff.

## ADDED Requirements

### Requirement: Persistent profile
The browser SHALL use a dedicated persistent Jakey profile, separate from the owner's personal browser, that survives restarts.

#### Scenario: Existing login
- **WHEN** Jakey revisits a site where he previously logged in
- **THEN** the session is reused without a new login

### Requirement: User-like actions
The browser SHALL navigate, click, type, select, scroll, upload, download, open tabs, and capture screenshots and network activity.

#### Scenario: Form completion
- **WHEN** a task requires filling a web form
- **THEN** Jakey fills and submits it, then verifies the confirmation

### Requirement: Live view
The system SHALL provide a live browser view and screenshot handoff for human interaction.

#### Scenario: Login handoff
- **WHEN** a site requires 2FA
- **THEN** Jakey posts a live-view request and waits in `waiting_human`

### Requirement: CAPTCHA detection
The browser service SHALL detect known CAPTCHA widgets by type, domain, iframe, and selectors and record the encounter.

#### Scenario: Unknown challenge
- **WHEN** a challenge does not match any detector
- **THEN** Jakey hands off to a human and records the trace

### Requirement: CAPTCHA playbooks
Solved challenges SHALL produce a versioned per-site playbook that can be replayed on the next encounter.

#### Scenario: Repeat encounter
- **WHEN** the same site challenge appears and a recent successful playbook exists
- **THEN** the playbook runs before human handoff

### Requirement: Solver adapters
The browser service SHALL support external or local solver adapters for configured CAPTCHA types and route by success, cost, and type.

#### Scenario: Solver failure
- **WHEN** the chosen solver fails or times out
- **THEN** the service tries the next route and finally human handoff

### Requirement: Playbook confidence
A playbook SHALL auto-run only above a success threshold and recent verification; failures SHALL mark it stale.

#### Scenario: Site changed
- **WHEN** a playbook fails twice in a row
- **THEN** it is disabled and the site falls back to solver or human

### Requirement: Artifact capture
Downloads, screenshots, and traces SHALL be stored as task artifacts with redaction of secrets.

#### Scenario: Downloaded PDF
- **WHEN** a task downloads a file
- **THEN** it is attached to the task report and the browser trace is retained
