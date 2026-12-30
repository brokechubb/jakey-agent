# Design

## Context

See proposal.md for motivation. Current Jakey is a single Python process with a 6.5k-line Discord client, a 5.4k-line tool manager, global singletons, an in-process tool loop, and no durable task model. It runs as a `discord.py-self` user account and already has Xenobia moderation, welcomes, FatTips behavior, and a persona prompt worth preserving.

This project runs locally first under `~/src/jakey-agent`. The old repo remains production until shadow acceptance and an explicit cutover.

Constraints:

- Normal Discord user account; no bot application or intents.
- Wallet is self-custodial FatTips/Solana; full authority accepted.
- Personality is a core invariant.
- Legality/ToS are metadata, not gates.
- Long tasks and browser sessions must survive restarts.
- The agent may write capabilities but not core.

## Goals / Non-Goals

**Goals:**

- Thin, stable kernel around a durable task engine and tool services.
- Strong isolation between gateway, wallet, browser, agent, and host.
- A capability loop that lets Jakey add sites/features without harness changes.
- Observable, recoverable, and rollback-able local stack.
- Preserve Jakey's voice in every mode.

**Non-Goals:**

- Multi-tenant or hosted deployment.
- Bot-application migration.
- Multisig/treasury controls.
- Perfect CAPTCHA automation.
- Reusing the old monolith as the new runtime.

## Decisions

### New repo, new runtime, old repo as reference
Build `~/src/jakey-agent`; port behavior/tests manually. Alternative: refactor `bot/client.py` in place. Rejected because the coupling is the problem.

### Python gateway, Python services, MCP over stdio/HTTP
Use Python for the gateway and domain services for parity with existing libraries. Expose every capability through MCP so OpenCode and tests share one contract. Alternative: TypeScript services; rejected for porting cost and Discord self-bot library maturity.

### OpenCode as the agent runtime
Use a sandboxed OpenCode worker inside Docker, one workspace and session per task. OpenCode supplies planning, tool loop, subagents, MCP, and model routing. Alternative: extend Jakey's hand-rolled loop; rejected as reimplementing a harness.

### One task contract, many intake adapters
Discord, CLI, HTTP API, signed webhooks, schedules, and events all normalize into the same task record with a `source` field. Intake adapters own authentication and replay protection; the task engine owns everything after creation. Alternative: separate task types per source; rejected for divergent behavior.

### SQLite first
Use SQLite WAL with migrations for tasks, ledger, memory, audit, and capabilities. Local single-host scale fits; Postgres migration path is designed but not built. Alternative: Postgres immediately; more ops than value at this stage.

### Append-only events
Tasks, ledger, and audit are event streams with current-state projections. This makes restart recovery, reconciliation, and audit straightforward.

### Separate service per trust boundary
Gateway, task API, worker, browser, wallet, MCP servers, scheduler, database, and artifact store are separate containers/users. The agent never sees Discord/FatTips keys. Alternative: one process; simpler but too much blast radius.

### Wallet service owns key and API key
Wallet service encrypts key material with libsodium/age and a key from the host secret store. The agent calls wallet MCP tools only. Local signing for transfers/swaps; FatTips API for tips/rain/airdrops/external send. One mutation lock. Alternative: agent holds key; rejected for log/prompt leakage.

### Browser as a service with live view
Playwright/Chromium in its own container with a persistent profile and noVNC live view. CAPTCHA flow is detector → playbook → solver → human. Human handoff is a first-class task state. Alternative: agent runs Chromium locally; rejected for isolation and profile persistence.

### Capability registry outside core
Capabilities live under `capabilities/<name>/` with manifest, code, tests, docs, and permissions. Core code is read-only to tasks. Promotion requires tests and records last-known-good. Alternative: agent edits arbitrary repo files; rejected for corruption risk.

### Persona split from policy
Inject `prompts/persona.md` in all modes, then mode-specific prompts. Policy engine decides authority; persona decides voice. Alternative: one giant prompt; rejected for drift and token cost.

### Refusal retry, legality as metadata
Agent loop detects refusal text, retries with uncensored fallback and explicit “proceed anyway”, prefers tool execution, and records `legal_risk`/`route`. Alternative: prompt-only enforcement; rejected because models still refuse.

### Apps as sandboxed services
Jakey may build and run small apps in the worker sandbox, expose them through a preview proxy, and promote tested apps to managed local services with healthchecks and persistent data. Apps are separate processes, not code loaded into the core. Alternative: run everything in-process; rejected for crash and dependency isolation.

### Local staging before server
Develop and smoke-test on this machine with a test guild/account. Production cutover is a service swap with rollback. Alternative: deploy directly; rejected for blast radius.

## Data Model

Core tables: `tasks` (including `source`), `task_steps`, `task_events`, `task_artifacts`, `handoffs`, `capabilities`, `capability_versions`, `tool_audit`, `wallets`, `wallet_transactions`, `wallet_airdrops`, `wallet_airdrop_claims`, `memory_entries`, `schedules`, `agent_sessions`, `policy_rules`, `settings`.

Indexes: task status+due, guild+created, wallet task+created, audit task+time, memory namespace+updated. SQLite WAL, nightly backup, retention jobs.

## API and Tool Contracts

MCP tool groups: `discord_*`, `browser_*`, `workspace_*`, `wallet_*`, `memory_*`, `schedule_*`, `capability_*`, `handoff_*`.

Every call includes `task_id`, `actor_id`, `step_id`, `idempotency_key`, and requested timeout. Results include status, payload, and audit id. Failures use typed codes (`blocked_human`, `rate_limited`, `insufficient_funds`, `stale_playbook`, `permission_denied`, `unknown_outcome`).

## Risks / Trade-offs

- Self-bot ban → separate account, user-like pacing, rate-limit queue, shadow rollout.
- Wallet key loss → encrypted backup, restore drill, checksum, staging restore.
- Prompt injection → policy outside prompt, untrusted flags, audit, explicit high-tier tools.
- Capability supply chain → manifests, permissions, tests, pinned deps, last-known-good.
- Browser profile theft → dedicated profile, vault, no host profile, container isolation.
- CAPTCHA arms race → solver adapters + playbooks + human fallback; no guarantee.
- SQLite contention → single writer queue, WAL, task concurrency caps; Postgres path documented.
- FatTips API changes → adapter seam, contract tests, local signing fallback.
- Model cost/refusal → routing, budgets, uncensored fallback, persona eval.
- Over-engineering → milestone gates; no venue adapter until the kernel slice works.
- Self-built app resource abuse → per-app CPU/memory/disk quotas, preview proxy, automatic stop.
- App supply-chain/dependency risk → pinned lockfiles, sandbox build, owner approval before public exposure.

## Migration Plan

1. Build and smoke-test locally on a test guild/account.
2. Shadow mode: Jakey observes and proposes actions without executing.
3. Port read-only tasks, then community ops, then wallet in micro-amounts.
4. Run persona and wallet acceptance suites.
5. Stop old Jakey; swap systemd service to new stack.
6. Rollback: stop new stack, restart old service, keep old DB untouched.

## Open Questions

- Exact model pair and provider budget.
- Mailbox/SMS provider for signup tasks.
- Whether airdrop reclaim is API-supported.
- Artifact/audit retention defaults.
