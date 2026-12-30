# Spec Delta

## Purpose

Lets Jakey remember users, guilds, tasks, and capabilities with provenance and trust so context improves without poisoning.

## ADDED Requirements

### Requirement: Namespaced memory
Memory SHALL be namespaced by user, guild, channel, task, and capability and SHALL NOT leak across namespaces.

#### Scenario: Two guilds
- **WHEN** the same user has different facts in two guilds
- **THEN** each guild sees only its own facts

### Requirement: Provenance and trust
Each memory SHALL record source, confidence, timestamp, expiry, and an untrusted flag.

#### Scenario: Web-derived fact
- **WHEN** a memory comes from a crawled page
- **THEN** it is stored untrusted until verified

### Requirement: Retrieval
Memory retrieval SHALL rank by namespace, recency, confidence, and query relevance within a context budget.

#### Scenario: Context limit
- **WHEN** retrieved memory exceeds the task context budget
- **THEN** lower-ranked entries are dropped first

### Requirement: Explicit writes
The agent SHALL be able to store and update memory through tools, and the owner SHALL be able to inspect, redact, or delete entries.

#### Scenario: Owner redaction
- **WHEN** the owner deletes a user memory
- **THEN** it no longer appears in retrieval

### Requirement: Automatic extraction
The system MAY extract candidate memories from conversations but SHALL apply confidence and trust rules before retrieval.

#### Scenario: Low-confidence extraction
- **WHEN** an extracted fact has low confidence
- **THEN** it is stored but not injected by default

### Requirement: Task summaries
Completed tasks SHALL produce a concise summary memory linked to the task and its artifacts.

#### Scenario: Follow-up task
- **WHEN** a follow-up references an earlier task
- **THEN** the summary is retrievable with a link to the original task

### Requirement: Decay and cleanup
Memory SHALL support TTL and cleanup without deleting pinned or owner-owned entries.

#### Scenario: Expired memory
- **WHEN** an entry passes its TTL
- **THEN** cleanup removes it unless pinned
