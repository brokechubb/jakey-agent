# Spec Delta

## Purpose

Lets Jakey build, run, preview, deploy, and retire his own small applications and services so future tasks can reuse them.

## ADDED Requirements

### Requirement: Application build
The runtime SHALL let a task scaffold and build a small app or service in its workspace using the available language toolchains.

#### Scenario: New app
- **WHEN** a task asks for a small web tool
- **THEN** Jakey creates the source, installs dependencies, and builds it in the sandbox

### Requirement: Sandbox run
Apps SHALL run inside the sandbox with CPU, memory, disk, and process limits.

#### Scenario: Runaway process
- **WHEN** an app exceeds its memory limit
- **THEN** it is stopped and the task reports the limit

### Requirement: Preview
A running app SHALL be reachable through a local preview URL and a Discord-visible link or screenshot where applicable.

#### Scenario: Preview ready
- **WHEN** an app starts successfully
- **THEN** Jakey posts the preview URL and a health result

### Requirement: Deployment
A tested app SHALL be deployable as a managed local service with a start command, healthcheck, restart policy, and persistent data directory.

#### Scenario: Promote app
- **WHEN** a task asks to keep an app
- **THEN** it is registered as a service and survives harness restarts

### Requirement: Service lifecycle
The owner SHALL be able to list, stop, restart, and remove deployed apps.

#### Scenario: Stop app
- **WHEN** the owner stops an app
- **THEN** the process stops and the route returns unavailable

### Requirement: Persistence
App data SHALL live under its assigned data directory and survive restart unless the task marks it ephemeral.

#### Scenario: Ephemeral app
- **WHEN** an app is marked ephemeral and the task ends
- **THEN** its data is cleaned up

### Requirement: Logs and health
Each app SHALL expose recent logs and a health status to the owner.

#### Scenario: Crash loop
- **WHEN** an app restarts repeatedly
- **THEN** health reports degraded and the task or owner is alerted

### Requirement: Capability packaging
Reusable app behavior SHALL be packaged as a capability and registered after tests.

#### Scenario: Reuse
- **WHEN** a later task needs the same app behavior
- **THEN** the capability is discovered without rebuilding it

### Requirement: Isolation
Apps SHALL NOT access wallet or Discord keys directly and SHALL reach them only through MCP or proxied service calls.

#### Scenario: App calls wallet
- **WHEN** an app needs a wallet balance
- **THEN** it calls the wallet service rather than reading a key
