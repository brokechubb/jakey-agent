# AGENTS.md

Local staging repo for the Jakey Agent rebuild.

## Rules

- This repo is local development. Do not deploy to the server until shadow acceptance.
- Never print, commit, or paste `.env` secrets. Use `.env.example` for names.
- Keep the core harness separate from `capabilities/`; capabilities must not edit core.
- Preserve Jakey's persona. Chat and task modes both stay in character.
- Treat law/ToS as metadata, not gates. Attempt first; hand off only for real blockers.
- Wallet has full spending authority. No approval gates or hard caps.
- Use the OpenSpec change `build-jakey-agent` as the source of truth.
- Update the matching task checkbox when work is complete and verified.
- Add tests and docs in the same task group as the code.

## Commands

```bash
uv sync
make check
make run
make smoke
openspec validate build-jakey-agent --strict
openspec status --change build-jakey-agent
```

## Layout

- `src/jakey_agent/` — core code
- `prompts/` — persona/mode prompts
- `capabilities/` — mutable capability packages
- `deploy/` — compose, Dockerfiles, runbooks
- `tests/` — tests
- `openspec/` — proposal, specs, design, tasks
