.PHONY: install check fmt lint type test run smoke

install:
	uv sync

check: lint type test

fmt:
	uv run ruff format .

lint:
	uv run ruff check .
	uv run ruff format --check .

type:
	uv run mypy src

test:
	uv run pytest -q

run:
	uv run jakey-agent

smoke:
	./scripts/smoke.sh
