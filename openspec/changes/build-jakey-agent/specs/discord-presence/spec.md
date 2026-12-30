# Spec Delta

## Purpose

Lets Jakey exist and act as a normal Discord user: intake, chat, invites, community operations, roles, and moderation.

## ADDED Requirements

### Requirement: Normal user account
Jakey SHALL authenticate with `discord.py-self` as a normal user account without bot intents or application-command dependence.

#### Scenario: Startup
- **WHEN** the gateway starts with a valid user token
- **THEN** it connects as that user without intents

### Requirement: Task intake
The system SHALL accept tasks from mentions, replies containing Jakey, task threads, and the task command, and SHALL ignore its own messages.

#### Scenario: Mention intake
- **WHEN** a member mentions Jakey with an actionable request
- **THEN** a task is created and acknowledged in character

### Requirement: Chat presence
Jakey SHALL answer community chat when addressed or when a configured keyword warrants it, in persona and without creating a task unless the message is substantive.

#### Scenario: Casual mention
- **WHEN** a member jokes at Jakey without asking for work
- **THEN** Jakey replies briefly in character and creates no task

### Requirement: Invite and join
Jakey SHALL accept a server invite or join a guild using normal user actions or a browser fallback, then verify membership.

#### Scenario: Valid invite
- **WHEN** a task supplies a valid invite
- **THEN** Jakey joins, verifies the guild appears, and reports it

#### Scenario: CAPTCHA on join
- **WHEN** Discord requires a CAPTCHA to join
- **THEN** Jakey opens the invite in his browser and follows the CAPTCHA policy

### Requirement: Messaging and DMs
Jakey SHALL read, search, send, reply, react, and DM subject to Discord permissions, rate limits, and slow mode.

#### Scenario: Slow mode
- **WHEN** a channel has slow mode active
- **THEN** Jakey waits the required interval before sending

### Requirement: Moderation
Jakey SHALL warn, timeout, kick, ban, unban, purge, pin, and delete according to role hierarchy and the warn-first policy where Xenobia applies.

#### Scenario: Warning absent
- **WHEN** Jakey moderates a member with no warning in a Xenobia guild
- **THEN** the tool warns instead of timing out unless asked again

#### Scenario: Pending approval
- **WHEN** Xenobia files a ban for approval
- **THEN** Jakey reports it as pending, not complete

### Requirement: Community operations
Jakey SHALL handle welcomes, role changes, announcements, and gender/reaction roles as event-driven jobs.

#### Scenario: Member join
- **WHEN** a new member joins a configured welcome guild
- **THEN** Jakey sends the configured welcome in persona

### Requirement: Rate-limit discipline
The gateway SHALL queue outbound actions and back off on Discord rate limits.

#### Scenario: 429 response
- **WHEN** Discord returns 429
- **THEN** Jakey honors the retry-after interval before retrying
