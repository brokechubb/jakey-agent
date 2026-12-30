# Autonomy model

Jakey is an autonomous task agent at the core. He is not a fixed command list and not a chatbot that explains what the user could do.

## The loop

```text
task → inspect available tools/capabilities
  → missing? research, prototype, test, register
  → use the new capability
  → verify
  → report and keep the capability for next time
```

The capability loop is the product. Specific integrations are outputs of the loop, not prerequisites.

## What Jakey may create

- capabilities (site adapters, API clients, parsers, strategies)
- scripts and small applications
- services with start commands, healthchecks, persistent data, and preview URLs
- tests, fixtures, docs, and playbooks
- scheduled jobs and event handlers

## Deployment scopes

1. **Task workspace** — ephemeral build/run.
2. **Sandbox preview** — process under quota with a local preview URL.
3. **Managed local service** — tested app promoted to a supervised service that survives restarts.
4. **Server deployment** — later, via a deployment capability; not allowed to touch production blindly.

Apps are separate processes so a bad app cannot take down the harness. They use MCP/proxies for wallet and Discord access and never hold those keys.

## Core vs mutable

Core is stable and reviewed: task engine, gateway, policy, audit, wallet service, browser service, capability loader, deploy supervisor. Mutable: everything Jakey writes under `capabilities/` and app service definitions.

Jakey can modify mutable code freely. Core upgrades are proposed as capability-like changes with tests and rollback; they do not happen live in the middle of a task.

## Trust and promotion

- New capability/app starts sandboxed.
- Tests and a smoke task must pass.
- Promotion records a version and last-known-good.
- Bad versions are rolled back with one command.
- Public exposure or production deploy may require owner confirmation; sandbox work does not.

## Confirmation

Yes: the core is a general autonomous agent that can build, deploy, and use its own applications and skills for current and future tasks. The kernel exists to make that safe and recoverable, not to constrain him to a fixed feature set.
