# Spec Delta

## Purpose

Defines the local service topology, isolation, secrets, backups, health, metrics, logs, staging, and cutover.

## ADDED Requirements

### Requirement: Service separation
Gateway, task API, worker, browser, wallet, MCP servers, scheduler, database, and artifact store SHALL run as separate services or OS users.

#### Scenario: Wallet compromise
- **WHEN** the agent container is compromised
- **THEN** the wallet and Discord keys remain outside it

### Requirement: Local staging
The project SHALL run locally first in a staging guild or test account, with production cutover only after shadow acceptance.

#### Scenario: Local smoke test
- **WHEN** a developer starts the stack
- **THEN** a scripted smoke task completes without touching production

### Requirement: Secrets
Secrets SHALL be stored outside the repo and agent container, with documented rotation and no secret logging.

#### Scenario: Log inspection
- **WHEN** logs are searched for the FatTips key
- **THEN** no plaintext key is found

### Requirement: Backups
The database, wallet mnemonic, browser profile, and capability registry SHALL have scheduled backups and tested restore steps.

#### Scenario: Database loss
- **WHEN** the database volume is lost in staging
- **THEN** restore from the latest backup succeeds within the documented procedure

### Requirement: Health and readiness
Each service SHALL expose health and readiness checks; the stack SHALL surface unhealthy dependencies.

#### Scenario: Wallet API down
- **WHEN** FatTips is unreachable
- **THEN** health reports degraded and tasks needing it wait or fail clearly

### Requirement: Structured logs and metrics
Services SHALL emit structured logs and key metrics: task counts, durations, failures, tool calls, wallet volume, browser sessions, and solver outcomes.

#### Scenario: Failure spike
- **WHEN** task failures exceed a threshold
- **THEN** an alert is raised with task ids

### Requirement: Restart policy
Long-running services SHALL restart on crash with backoff, while preserving task state.

#### Scenario: Worker crash
- **WHEN** the worker crashes
- **THEN** it restarts and recovers interrupted tasks from the database

### Requirement: Retention
Artifacts, logs, audit, wallet ledger, and browser traces SHALL have configurable retention.

#### Scenario: Old artifact
- **WHEN** an artifact passes retention
- **THEN** it is removed but its metadata remains

### Requirement: Cutover
Production cutover SHALL be a documented service swap with rollback to the old Jakey.

#### Scenario: Failed cutover
- **WHEN** acceptance fails after cutover
- **THEN** the old service is restarted and the new stack disabled
