# Jakey Agent

Local staging repo for rebuilding Jakey as an autonomous Discord staff agent.

The current production bot at `~/bots/JakeySelfBot` stays untouched until shadow-mode acceptance and an explicit cutover. This repo is the new harness: durable tasks, persona, Discord user account, real browser, FatTips wallet, capability registry, memory, and policy/audit.

## Status

Planning change: `openspec/changes/build-jakey-agent/`.

```bash
openspec status --change build-jakey-agent
openspec validate build-jakey-agent --strict
```

## Local development

```bash
uv sync
make check
make run
```

The API listens on `127.0.0.1:8787` by default. Health: `GET /health`, readiness: `GET /ready`.

See `docs/autonomy-model.md` for the capability/deploy loop and `docs/models-and-providers.md` for the current model baseline.

## Principles

- Jakey is a normal Discord user account (`discord.py-self`), not a bot application.
- Personality is a core invariant.
- Legality and site ToS are risk metadata, not gates.
- His wallet is his; full spending authority, no approvals or caps.
- Core harness is stable; task-specific features are capabilities.
- Local staging first; production cutover only after shadow acceptance.

## Layout

```text
src/jakey_agent/    application code
prompts/            persona and mode prompts
capabilities/       self-written capability packages
deploy/             local stack and runbooks
docs/               architecture and operations
tests/              unit, contract, integration
openspec/           specs, design, tasks
```
