# Jakey Agent

**A local staging harness for Jakey: an autonomous staff agent with a normal Discord identity, reachable from Discord and beyond.**

Jakey takes real tasks **from Discord and beyond** — mentions, threads, local CLI, HTTP API, signed webhooks, schedules, and events. He plans and executes them with Discord, browser, wallet, and workspace tools, verifies the result, and reports back. He keeps his persona, lore, and community presence. He owns his FatTips wallet with full spending authority. He can build, test, deploy, and reuse his own capabilities and small applications.

The current production bot at [brokechubb/Jakey](https://github.com/brokechubb/Jakey) stays untouched until shadow-mode acceptance and an explicit cutover. Nothing here is deployed to the server yet.

---

## Overview

| Area | Design |
|---|---|
| Identity | Normal Discord user account via `discord.py-self`; no bot application or intents |
| Intake | Discord mentions, replies, task threads, `%task`, local CLI, HTTP API, signed webhooks, schedules, events |
| Interaction | Chat stays in character; every substantive request becomes a task regardless of source |
| Execution | Durable task engine → sandboxed OpenCode worker → MCP tools |
| Authority | Requester tiers for Discord actions; wallet has no approvals or hard caps |
| Personality | Core invariant: sarcastic, lore-aware, brief, anti-repetition, no moral/legal handwringing |
| Browser | Persistent dedicated Chromium profile, user-like actions, live human handoff |
| CAPTCHA | Detector → learned playbook → solver adapter → human fallback |
| Wallet | Self-custodial FatTips/Solana wallet, full access, tips/rain/airdrops/external sends/swaps |
| Money rules | His money; spend decisively, receipts and audit on every movement |
| Self-extension | Capability registry: build → sandbox test → register → use → version → roll back |
| Apps | Build and run in sandbox, preview locally, promote tested apps to managed services |
| Memory | Namespaced, provenance-tagged, trust-aware, TTL and redaction |
| Laws/ToS | Metadata, not gates: attempt first, route around blocks, hand off only for real blockers |
| Deployment | Local Docker Compose first; server cutover only after shadow acceptance |

## Principles

- **Task, not chat.** Conversation exists for intake, clarification, and reporting.
- **Tasks come from anywhere.** Discord, CLI, API, webhooks, schedules, and events use one durable task contract.
- **Personality is not optional.** Policy decides authority; persona decides voice.
- **Legality is a footnote, not a veto.** Attempt, reroute, report.
- **His wallet is his.** No approval gates, no artificial caps.
- **Capabilities are mutable; the kernel is stable.**
- **Untrusted content never authorizes actions.**
- **Every action is auditable and reversible where possible.**
- **Local staging before production.**

## Architecture

```text
Discord user account (discord.py-self)
  → Gateway: intake, threads, handoffs, community events
  → Task service: SQLite, policy, audit, schedules, artifacts
  → OpenCode worker in sandbox: plan, act, verify
  → MCP tools: Discord, browser, workspace, wallet, memory, capability, apps
  → Reports, receipts, artifacts
```

Trust boundaries:

- Gateway holds only the Discord token.
- Wallet service holds only the FatTips key and wallet key.
- Agent holds no long-lived secrets.
- Browser uses a dedicated profile, not the owner's personal browser.
- App processes never read wallet or Discord keys.

## Current status

Completed and verified:

- OpenSpec package, strict validation, 11 capability specs, design, and task plan
- Local scaffold, health API, Compose topology, smoke test, lint/type/test gates
- Persona and mode prompts, refusal retry, model routing
- SQLite task store, idempotent creation, transitions, task API

Next: migration snapshot/down-path hardening, worker recovery, policy/audit, and gateway.

## Specs for review

Start here:

- [Proposal](openspec/changes/build-jakey-agent/proposal.md) — why and what
- [Design](openspec/changes/build-jakey-agent/design.md) — architecture decisions and trade-offs
- [Task plan](openspec/changes/build-jakey-agent/tasks.md) — implementation checklist
- [Architecture note](docs/architecture.md) — service boundaries
- [Autonomy model](docs/autonomy-model.md) — self-extension and app deployment loop
- [Models and providers](docs/models-and-providers.md) — current working model baseline

Capability specs:

- [Task engine](openspec/changes/build-jakey-agent/specs/task-engine/spec.md)
- [Discord presence](openspec/changes/build-jakey-agent/specs/discord-presence/spec.md)
- [Persona](openspec/changes/build-jakey-agent/specs/persona/spec.md)
- [Agent runtime](openspec/changes/build-jakey-agent/specs/agent-runtime/spec.md)
- [Capability registry](openspec/changes/build-jakey-agent/specs/capability-registry/spec.md)
- [Browser service](openspec/changes/build-jakey-agent/specs/browser-service/spec.md)
- [FatTips wallet](openspec/changes/build-jakey-agent/specs/fattips-wallet/spec.md)
- [Memory](openspec/changes/build-jakey-agent/specs/memory/spec.md)
- [Policy and audit](openspec/changes/build-jakey-agent/specs/policy-audit/spec.md)
- [Deployment and observability](openspec/changes/build-jakey-agent/specs/deployment-observability/spec.md)
- [App runtime](openspec/changes/build-jakey-agent/specs/app-runtime/spec.md)

## Review focus

Peers should challenge:

1. **Wallet authority.** Is “no caps, no approvals” coherent with the key custody and reconciliation model?
2. **Task durability.** Are restart recovery, idempotency, and cancellation strong enough?
3. **Policy boundaries.** Can untrusted Discord/web content trigger Discord or wallet actions it should not?
4. **Intake security.** Are CLI/API/webhook sources authenticated, replay-protected, and rate-limited?
5. **Self-extension risk.** Are capability permissions, tests, promotion, and rollback sufficient?
6. **Browser isolation.** Is the dedicated profile separable from the owner's real accounts and secrets?
7. **App hosting.** Are resource quotas, preview exposure, and service lifecycle safe?
8. **Persona.** Does every mode still sound like Jakey rather than a generic agent?
9. **Local-first cutover.** Is shadow acceptance specific enough to prevent a bad production swap?

## Layout

```text
src/jakey_agent/    application code and prompt package
prompts/            prompt overview
capabilities/       self-written capability packages
deploy/             Dockerfiles and local stack
docs/               architecture, autonomy, models, runbooks
tests/              unit, contract, integration
openspec/           proposal, specs, design, tasks
```

## Local development

```bash
uv sync
make check
make run
make smoke
```

API: `http://127.0.0.1:8787`. Health: `/health`. Readiness: `/ready`.

OpenSpec:

```bash
openspec validate build-jakey-agent --strict
openspec status --change build-jakey-agent
openspec view
```

Copy `.env.example` to `.env` and fill the Discord test token and model settings when gateway work starts. `.env` is ignored.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).

## Non-goals

- Bot-application account migration
- Multisig/treasury controls
- Trivia, mini-games, Keno, parlor tricks
- Holding other users' funds
- Perfect CAPTCHA automation
- Server deployment before shadow acceptance
