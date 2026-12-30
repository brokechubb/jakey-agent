#!/usr/bin/env bash
set -euo pipefail

PORT="${JAKEY_SMOKE_PORT:-8799}"
LOG="$(mktemp)"

cleanup() {
  if [[ -n "${PID:-}" ]]; then
    kill "$PID" 2>/dev/null || true
    wait "$PID" 2>/dev/null || true
  fi
  rm -f "$LOG"
}
trap cleanup EXIT

uv run uvicorn jakey_agent.api.app:app --host 127.0.0.1 --port "$PORT" >"$LOG" 2>&1 &
PID=$!

for _ in $(seq 1 30); do
  if curl -fsS "http://127.0.0.1:${PORT}/health" >/dev/null; then
    echo "smoke: ok"
    exit 0
  fi
  sleep 0.2
done

echo "smoke: api did not become healthy" >&2
cat "$LOG" >&2
exit 1
