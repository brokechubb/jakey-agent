# Spec Delta

## Purpose

Turns a Discord request into a durable, inspectable task that is planned, executed, verified, and reported, including across restarts.

## ADDED Requirements

### Requirement: Task creation
The system SHALL create exactly one task for each accepted substantive request, with requester, guild, channel, objective, risk metadata, and a unique idempotency key.

#### Scenario: Duplicate delivery
- **WHEN** the same Discord message is delivered twice
- **THEN** exactly one task exists for that message

#### Scenario: Simple command bypass
- **WHEN** a request maps to a deterministic command such as status
- **THEN** the command runs without creating a full task

### Requirement: Task sources
The system SHALL accept the same task contract from Discord, local CLI, HTTP API, signed webhooks, schedules, and internal events, recording the source on every task.

#### Scenario: CLI intake
- **WHEN** a developer submits a task from the local CLI
- **THEN** it is stored with source=cli and follows the same lifecycle

#### Scenario: Replayed webhook
- **WHEN** a signed webhook is delivered twice with the same delivery id
- **THEN** exactly one task exists

#### Scenario: Scheduled task
- **WHEN** a schedule becomes due
- **THEN** it creates a task with source=schedule and no chat requester

### Requirement: Task lifecycle
A task SHALL move through received, triaged, planned, running, waiting_human, verifying, and a terminal done, failed, or cancelled state.

#### Scenario: Successful completion
- **WHEN** execution and verification succeed
- **THEN** the task reaches done and posts a result receipt

#### Scenario: Unresolved execution
- **WHEN** execution fails after retries
- **THEN** the task reaches failed and reports the exact blocker

### Requirement: Restart recovery
The system SHALL persist task and step state so an interrupted task can resume or fail safely after a service restart.

#### Scenario: Worker restart mid-task
- **WHEN** the worker restarts while a task is running
- **THEN** the task resumes from its last committed step or is marked failed with a recovery note

### Requirement: Background and schedule
Tasks SHALL support background execution and one-off, cron, event, and wait-until triggers.

#### Scenario: Delayed follow-up
- **WHEN** a task requests a follow-up in one hour
- **THEN** it sleeps durably and resumes at the due time

### Requirement: Cancellation and pause
Requesters and the owner SHALL be able to cancel a task; the owner SHALL be able to pause and resume the task engine.

#### Scenario: Requester cancels
- **WHEN** the requester cancels a running task
- **THEN** execution stops at the next safe boundary and the task reaches cancelled

### Requirement: Artifact delivery
The system SHALL store task artifacts and attach them to the task report, honoring retention rules.

#### Scenario: Generated file
- **WHEN** a task generates a file
- **THEN** the file is stored under the task artifact root and attached to the final report

### Requirement: Honest progress
A running task SHALL post concise progress and SHALL NOT claim completion before verification.

#### Scenario: Unverified result
- **WHEN** execution ends but verification has not run
- **THEN** the report says verification is pending
