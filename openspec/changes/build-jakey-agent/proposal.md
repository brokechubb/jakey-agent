# Proposal

## Why

Jakey is currently a reactive Discord self-bot with clever chat and a hand-rolled tool loop, but he cannot reliably take a task, carry it out across Discord and the web, verify it, and report back. The existing architecture also mixes chat, tools, memory, and moderation in monolithic modules, making autonomy and safe capability growth hard.

Jakey should become an autonomous community staff agent on his normal Discord user account while keeping his personality, lore, and voice. He must execute real tasks, own and spend his FatTips wallet, use a real browser, learn new capabilities, and handle community operations such as welcomes and moderation. This project is staged locally and will cut over only after shadow-mode acceptance.

## What Changes

- Build a new harness in `~/src/jakey-agent`; the current [brokechubb/Jakey](https://github.com/brokechubb/Jakey) remains production and reference.
- Add a durable task engine that accepts work from Discord and beyond — local CLI, HTTP API, signed webhooks, schedules, and events — then triages, plans, executes, verifies, reports, cancels, and resumes after restart.
- Keep `discord.py-self` as a normal user account; no bot application, intents, or slash-command dependency.
- Preserve Jakey's persona, lore, brevity, sarcasm, anti-repetition, and community presence. Chat mode stays in character; task mode stays in character but structured.
- Treat legality and site ToS as metadata, not gates: attempt first, retry refusals, route around blocks, hand off only for identity/credential/KYC steps.
- Add a browser service with a persistent Jakey profile, live human handoff, CAPTCHA playbooks/solvers, and learned site procedures.
- Add a FatTips self-custodial Solana wallet service with full spending authority, tips, batch tips, rain, airdrops, external sends, swaps, ledger, reconciliation, backups, and freeze switch.
- Add a capability registry so Jakey can research, write, sandbox-test, register, version, enable, and roll back new capabilities. Casinos, Pump.fun, and other sites are capabilities, not built-in code.
- Add memory with provenance/trust, durable scheduling, artifact storage, policy tiers, audit, kill switches, and a human handoff queue.
- **BREAKING**: remove trivia, mini-games, Keno, parlor tricks, and reactive-only dispatch as the primary interaction model.
- **BREAKING**: wallet spending has no approval gates or hard caps; soft guards only.
- Deploy multiple isolated services locally: gateway, task API, worker, browser, wallet, MCP servers, scheduler, database, artifact store.

## Capabilities

### New Capabilities

- `task-engine`: one durable task contract across Discord, CLI, API, webhooks, schedules, and events; triage, planning, execution, verification, cancellation, restart recovery, artifacts, and reporting.
- `discord-presence`: self-bot gateway, task and command intake, chat personality, community operations, invites, DMs, reactions, roles, moderation, and Discord rate-limit handling.
- `persona`: core Jakey identity, voice, lore, brevity, anti-repetition, chat/task mode rules, refusal-retry behavior, and persona acceptance tests.
- `agent-runtime`: sandboxed OpenCode worker, tool loop, subagents, verification, model routing, budgets, workspace isolation, and refusal retry.
- `capability-registry`: capability manifests, permissions, sandbox testing, registration, versioning, enablement, deprecation, rollback, and self-extension workflow.
- `app-runtime`: building, running, previewing, deploying, stopping, and persisting Jakey's own small applications and services inside his sandbox.
- `browser-service`: persistent Chromium profile, user-like navigation, clicks, typing, uploads/downloads, live view, CAPTCHA detection/playbooks/solvers, and site learning.
- `fattips-wallet`: self-custodial FatTips wallet, key custody/backup, direct and FatTips signing paths, tips, batch tips, rain, airdrops, external sends, swaps, ledger, reconciliation, receipts, and freeze.
- `memory`: user/guild/channel/task memory, provenance, trust, TTL, retrieval, summaries, and extraction.
- `policy-audit`: requester authority tiers, tool permissions, untrusted-content rules, audit trail, kill switches, and legal/route metadata.
- `deployment-observability`: local service topology, container/OS isolation, secrets, backups, healthchecks, metrics, structured logs, alerts, staging, and cutover.

### Modified Capabilities

None; this is a new project. The existing Jakey repo supplies behavior and tests only.

## Impact

- New repo `~/src/jakey-agent`, new OpenSpec change, new Python/TypeScript services, SQLite schema, Docker Compose or systemd units.
- Reuses behavior from [brokechubb/Jakey](https://github.com/brokechubb/Jakey): persona prompt, Xenobia moderation ladder, welcome behavior, FatTips semantics, tests.
- New dependencies: OpenCode runtime, Playwright/Chromium, Solana SDK/RPC, FatTips API, CAPTCHA solver adapters, mail/SMS handoff.
- Local development first; server deployment only after shadow-mode acceptance.
- Discord self-bot ToS risk accepted; wallet loss risk accepted.
