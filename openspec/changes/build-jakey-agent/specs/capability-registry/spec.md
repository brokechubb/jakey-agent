# Spec Delta

## Purpose

Lets Jakey acquire, test, register, version, enable, and roll back new capabilities without changing the core harness.

## ADDED Requirements

### Requirement: Capability package
Each capability SHALL have a manifest with name, version, permissions, entrypoint, description, and tests.

#### Scenario: Missing manifest
- **WHEN** a capability lacks a manifest
- **THEN** the registry rejects it

### Requirement: Sandbox test
A capability SHALL pass its sandbox or paper tests before it can be enabled for live tasks.

#### Scenario: Failing test
- **WHEN** capability tests fail
- **THEN** it remains disabled and the failure is reported

### Requirement: Permission declaration
A capability SHALL declare browser, wallet, Discord, network, and filesystem permissions; the runtime SHALL grant only declared permissions.

#### Scenario: Undeclared wallet
- **WHEN** a capability calls a wallet tool without declaring wallet permission
- **THEN** the call is denied

### Requirement: Versioning and rollback
Every installed capability version SHALL be retained with a last-known-good marker, and enabling a bad version SHALL be reversible.

#### Scenario: Bad update
- **WHEN** an updated capability fails in live use
- **THEN** the previous version can be restored with one command and an audit entry

### Requirement: Discovery
The registry SHALL expose enabled capabilities and their tool schemas to the runtime at task start.

#### Scenario: New capability
- **WHEN** a capability is enabled and the runtime starts a task
- **THEN** its tools are available without a harness rebuild

### Requirement: Self-extension task
The system SHALL support an `onboard_capability` task that researches, prototypes, tests, registers, and requests promotion of a new capability.

#### Scenario: New venue
- **WHEN** a task asks to onboard a new site
- **THEN** the workflow produces a tested capability package, not just a one-off script

### Requirement: Deprecation
Capabilities SHALL be deprecatable without breaking tasks that do not use them.

#### Scenario: Deprecated capability
- **WHEN** a capability is deprecated
- **THEN** it is hidden from new tasks but remains loadable for pinned versions

### Requirement: Core immutability
Capability installs SHALL NOT overwrite core code, schema, or deploy files.

#### Scenario: Core edit attempt
- **WHEN** a capability writes outside its package
- **THEN** the registry flags the change or rejects it
