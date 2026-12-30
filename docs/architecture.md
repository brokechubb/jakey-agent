# Architecture

Source of truth: `openspec/changes/build-jakey-agent/design.md`.

```text
Discord + CLI + API + webhooks + schedules + events
  → intake adapters
  → task service (SQLite, policy, audit, scheduler)
  → OpenCode worker (sandbox)
  → MCP tools (Discord, browser, wallet, memory, workspace, capability, apps)
  → artifacts / reports
```

The wallet service owns the FatTips key and wallet key. The gateway owns the Discord token. The agent holds neither.
