# Spec Delta

## Purpose

Runs an isolated reasoning and execution loop with planning, tools, subagents, verification, budgets, and model routing.

## ADDED Requirements

### Requirement: Isolated worker
The agent runtime SHALL execute in a sandbox with only its task workspace, MCP tools, and required network access.

#### Scenario: Host secret isolation
- **WHEN** the agent inspects its environment
- **THEN** it sees no Discord token, FatTips API key, or wallet key

### Requirement: Tool loop
The runtime SHALL plan and call MCP tools iteratively until verification succeeds, the task blocks, or a budget is exhausted.

#### Scenario: Multi-step task
- **WHEN** a task needs research then an action
- **THEN** the runtime executes both in sequence and verifies the outcome

### Requirement: Verification
Before marking a task done, the runtime SHALL check the result against the task acceptance criteria or a reviewer step.

#### Scenario: Partial result
- **WHEN** execution produced only part of the requested output
- **THEN** verification fails and the runtime continues or reports the gap

### Requirement: Subagents
The runtime SHALL be able to spawn bounded subagents for parallel research or implementation and collect their results.

#### Scenario: Parallel research
- **WHEN** a task requires several independent sources
- **THEN** subagents can gather them concurrently and return summaries

### Requirement: Model routing
The system SHALL route chat, triage, planning, coding, and review to configured models, with an uncensored fallback that passes persona evaluation.

#### Scenario: Model refusal
- **WHEN** the active model refuses an available action
- **THEN** the runtime retries with the fallback model and explicit proceed instruction

### Requirement: Budgets
The runtime SHALL enforce per-task step, time, and token budgets and stop safely at the limit.

#### Scenario: Step limit
- **WHEN** a task reaches its step limit
- **THEN** the runtime stops, preserves artifacts, and reports the unfinished remainder

### Requirement: Per-task workspace
Each task SHALL receive an isolated workspace and browser context, cleaned or retained per policy.

#### Scenario: Two concurrent tasks
- **WHEN** two tasks run concurrently
- **THEN** they cannot read each other's workspace

### Requirement: Capability writes
The runtime SHALL write new capabilities only to the mutable capability area and SHALL NOT modify the core harness during a task.

#### Scenario: Self-extension
- **WHEN** a task requires a missing capability
- **THEN** the runtime creates it under the capability registry and tests it
