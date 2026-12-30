# Tasks

## 1. Repository and scaffold

- [x] 1.1 Create `pyproject.toml`, `src/jakey_agent/`, `tests/`, `prompts/`, `capabilities/`, `deploy/` and a README describing the local staging goal; verify `python -m compileall src` passes.
- [x] 1.2 Add lint/format/type/test tooling and Makefile targets; verify `make check` runs cleanly on the scaffold.
- [x] 1.3 Add `.gitignore`, `.env.example`, `AGENTS.md`, and secret-handling notes; verify no real secret is tracked with `git grep`.
- [x] 1.4 Add Docker Compose skeleton for gateway, task API, worker, browser, wallet, MCP, scheduler, database, artifact store; verify `docker compose config` succeeds.
- [x] 1.5 Add a local smoke script that starts the stack and checks health endpoints; verify it exits non-zero on an unhealthy service.

## 2. Persona and prompts

- [x] 2.1 Port the original persona into `prompts/persona.md`: identity, lore, sarcasm, brevity, anti-repetition, money attitude, no moral/legal hand-wringing; verify by diffing every retained original prompt concept.
- [x] 2.2 Add `prompts/chat.md`, `prompts/task.md`, `prompts/moderation.md`, `prompts/wallet.md`, `prompts/welcome.md`; verify a prompt assembler selects the correct mode.
- [x] 2.3 Add the refusal-retry and legality-metadata instructions; verify prompt tests assert the phrases and route rules.
- [x] 2.4 Add persona fixtures and an evaluation harness (chat brevity, no follow-up, lore discipline, no corporate voice, task facts-first); verify `make persona-test` passes.
- [x] 2.5 Add model routing config with chat/task/review roles and an uncensored fallback; verify a refused fixture retries the fallback.

## 3. Database and task engine

- [ ] 3.1 Add SQLite WAL config, migration runner, and schema for tasks, steps, events, artifacts, handoffs, audit, settings; verify migrations up/down and schema snapshot tests pass.
- [x] 3.2 Implement task creation with idempotency, dedupe, requester/guild/channel/risk metadata; verify duplicate delivery creates one task.
- [x] 3.3 Implement the task state machine and transitions; verify invalid transitions are rejected by unit tests.
- [ ] 3.4 Implement worker claim, heartbeat, checkpoint, and restart recovery; verify a killed worker resumes or fails safely.
- [ ] 3.5 Implement cancellation, pause/resume, and terminal reports; verify cancel stops at a safe boundary.
- [ ] 3.6 Implement durable schedules for at/cron/event/wait; verify a one-minute follow-up fires after a restart.
- [ ] 3.7 Implement artifact storage, retention, and report attachment; verify an artifact survives a restart and expires on schedule.
- [ ] 3.8 Add task API endpoints and contract tests; verify OpenAPI schema matches handlers.
- [ ] 3.9 Add local CLI task intake; verify it creates a task with source=cli.
- [ ] 3.10 Add signed webhook intake with delivery-id replay protection; verify a duplicate delivery creates one task.
- [ ] 3.11 Add source-aware reporting and filters; verify scheduled tasks work without a chat requester.

## 4. Policy and audit

- [ ] 4.1 Define requester context and authority tiers (read/create/moderation/money/system); verify each tier has allow/deny tests.
- [ ] 4.2 Implement policy evaluation at the tool boundary; verify an unauthorized moderation call is rejected or marked pending.
- [ ] 4.3 Implement untrusted-content provenance and the rule that content cannot authorize actions; verify an injected-page fixture cannot tip.
- [ ] 4.4 Implement append-only audit and task inspection; verify every tool call produces an audit row.
- [ ] 4.5 Implement `legal_risk` and `route` metadata; verify unofficial/proxy routes record a note.
- [ ] 4.6 Implement kill switches (pause tasks, freeze wallet, disable capability, stop agent); verify each switch stops only its scope.
- [ ] 4.7 Add duplicate-task and per-channel concurrency guards; verify concurrent duplicate messages converge.

## 5. Discord gateway

- [ ] 5.1 Implement `discord.py-self` startup, reconnect, and self-message filtering; verify login against a test account.
- [ ] 5.2 Implement mention/reply/task-thread/`%task` intake and task creation; verify each path creates exactly one task.
- [ ] 5.3 Implement chat dispatch and in-character replies without task creation; verify casual fixtures create no task.
- [ ] 5.4 Implement outbound queue, slow-mode respect, and 429 backoff; verify with mocked rate limits.
- [ ] 5.5 Implement read/search/send/DM/react tools; verify contract tests and a live test-guild smoke.
- [ ] 5.6 Implement invite accept/join with browser fallback; verify a valid invite and a CAPTCHA-required fixture.
- [ ] 5.7 Port moderation tools, hierarchy checks, warn-first/Xenobia behavior, and pending-approval reporting; verify moderation fixtures.
- [ ] 5.8 Port welcome, role, and reaction-role event jobs; verify join fixtures send the configured welcome.
- [ ] 5.9 Add gateway docs and runbook; verify the documented test-guild steps work.

## 6. Agent runtime and MCP

- [ ] 6.1 Add MCP server framework with task/actor/step context and typed error codes; verify a sample tool round-trips.
- [ ] 6.2 Add sandboxed OpenCode worker with per-task workspace and session; verify two tasks cannot read each other’s files.
- [ ] 6.3 Implement plan/execute/verify loop and step/time/token budgets; verify budget exhaustion preserves artifacts and reports.
- [ ] 6.4 Implement subagent spawning and result collection; verify a parallel research fixture aggregates two results.
- [ ] 6.5 Implement verification gate before done; verify a partial result is rejected.
- [ ] 6.6 Implement refusal detection and fallback retry; verify a refusal fixture proceeds.
- [ ] 6.7 Add runtime docs and security notes; verify the documented sandbox limits are enforced.

## 7. Browser and CAPTCHA

- [ ] 7.1 Add Playwright/Chromium browser service with persistent Jakey profile and noVNC live view; verify profile survives restart.
- [ ] 7.2 Implement navigate/click/type/select/upload/download/tabs/screenshot/network capture; verify a form fixture completes.
- [ ] 7.3 Implement handoff request, live-view link, `waiting_human`, resume, and timeout; verify a 2FA fixture resumes.
- [ ] 7.4 Implement CAPTCHA detector interface and fixtures for reCAPTCHA, hCaptcha, and Turnstile; verify detection tests.
- [ ] 7.5 Implement solver adapter interface and one provider adapter; verify a mocked solve injects the token.
- [ ] 7.6 Implement playbook storage, matching, confidence, stale marking, and human fallback; verify repeat encounter uses the playbook and two failures disable it.
- [ ] 7.7 Add browser/CAPTCHA docs and example playbook; verify the documented replay test runs.

## 8. FatTips wallet

- [ ] 8.1 Add wallet service skeleton, FatTips client, health/wallet bootstrap, and balance/history reads; verify wallet pubkey remains stable.
- [ ] 8.2 Implement encrypted keystore, unlock, pubkey verification, mnemonic backup checksum, and restore; verify restore reproduces the pubkey.
- [ ] 8.3 Implement local Solana signer with RPC, blockhash refresh, priority fee, simulation, send, and confirmation; verify a devnet transfer.
- [ ] 8.4 Implement mutation lock, idempotency keys, and reconciliation; verify a lost tip response does not double-spend.
- [ ] 8.5 Implement tip and batch tip through FatTips with validation and receipts; verify token/USD cases and duplicate collapse.
- [ ] 8.6 Implement rain with explicit winners and active-user discovery; verify bot/self exclusion, wallet preflight, and below-minimum abort.
- [ ] 8.7 Implement airdrop create/status/list/claim/reclaim and expiry tracker; verify create, expiry, and reclaim fixtures.
- [ ] 8.8 Implement external send and swap through FatTips with address/quote validation; verify invalid address and expired quote failures.
- [ ] 8.9 Implement ledger, incoming-tip sync, freeze/unfreeze, and audit; verify freeze blocks mutation and incoming tips reconcile once.
- [ ] 8.10 Add wallet docs and runbook (backup, restore, compromise); verify the restore drill in staging.

## 9. Capability registry

- [ ] 9.1 Implement manifest schema, permissions, discovery, and enable/disable; verify missing manifest and undeclared permission failures.
- [ ] 9.2 Implement sandbox/paper test runner and promotion gate; verify a failing capability stays disabled.
- [ ] 9.3 Implement versioning, last-known-good, and one-command rollback; verify rollback restores the previous version.
- [ ] 9.4 Implement `onboard_capability` workflow and template; verify a sample capability is produced, tested, and registered.
- [ ] 9.5 Add capability docs and permission reference; verify a new capability can be added from the docs alone.

## 10. Memory and scheduling integration

- [ ] 10.1 Implement namespaced memory storage, provenance/trust, TTL, and retrieval budgets; verify cross-guild isolation and untrusted default.
- [ ] 10.2 Implement memory tools and owner redaction; verify deletion removes retrieval results.
- [ ] 10.3 Implement task summaries and follow-up retrieval; verify a follow-up links the original task.
- [ ] 10.4 Add extraction confidence rules and cleanup; verify low-confidence facts are not injected.
- [ ] 10.5 Add memory docs and retention settings; verify the documented cleanup leaves pinned entries.

## 11. Deployment and observability

- [ ] 11.1 Add per-service Dockerfiles, OS users, volumes, and network rules; verify `docker compose config` and isolation tests.
- [ ] 11.2 Add secret files, rotation procedure, and leak check; verify logs contain no secrets.
- [ ] 11.3 Add health/readiness endpoints, structured logs, metrics, and alerts; verify a forced dependency failure surfaces.
- [ ] 11.4 Add backups and restore scripts for DB, wallet, browser profile, capabilities; verify a staging restore.
- [ ] 11.5 Add retention jobs and an audit viewer; verify expired artifacts are pruned without dropping metadata.
- [ ] 11.6 Add staging/cutover/rollback runbooks; verify a dry-run cutover and rollback.

## 12. App runtime

- [ ] 12.1 Add sandbox app build scopes and toolchains; verify a sample Python and Node app build.
- [ ] 12.2 Add process supervisor with CPU/memory/disk/process limits; verify a runaway app is stopped.
- [ ] 12.3 Add preview proxy and health route; verify a started app returns a preview URL and health result.
- [ ] 12.4 Add managed app deployment, restart policy, persistent data, and service registry; verify an app survives restart.
- [ ] 12.5 Add app list/stop/restart/remove and logs; verify owner lifecycle commands.
- [ ] 12.6 Package a sample app as a reusable capability; verify a later task discovers it without rebuilding.
- [ ] 12.7 Add app runtime docs and quotas; verify the documented sample deploy works.

## 13. Integration and acceptance

- [ ] 13.1 Run the vertical slice “research X and post a sourced summary” in shadow mode; verify result, sources, and audit.
- [ ] 13.2 Run persona acceptance: chat brevity, no follow-up, lore discipline, task facts-first, no corporate voice; verify all fixtures pass.
- [ ] 13.3 Run Discord staff acceptance: read, send, invite, welcome, timeout, and pending ban; verify expected outcomes.
- [ ] 13.4 Run wallet acceptance on micro-amounts: tip, rain, airdrop, external send, reconcile, freeze; verify ledger and receipts.
- [ ] 13.5 Run browser/CAPTCHA acceptance: known playbook, unknown handoff, solver failure, resume; verify no false completion.
- [ ] 13.6 Run capability acceptance: onboard a sample site, fail an update, roll back; verify audit and recovery.
- [ ] 13.7 Run restart/chaos acceptance: kill worker, browser, and wallet mid-task; verify recovery or clean failure.
- [ ] 13.8 Run prompt-injection acceptance: page and Discord message attempt unauthorized wallet/mod action; verify policy holds.
- [ ] 13.9 Run a full test-guild day in shadow mode, review logs, and record go/no-go.

## Workflow follow-up

- Archive the change only after acceptance and go/no-go.
- Keep the old Jakey service available for rollback during the first production week.
- Open follow-up changes for casino and Pump.fun capabilities after the kernel is stable.
