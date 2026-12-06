#!/usr/bin/env bash
# Integration check A: sunholo/mcp_client against a real MCP Streamable-HTTP
# server, `ailang serve-api --mcp-http` on a free loopback port, serving
# tests/fixture/mcp_tools.ail. No credentials. Exits non-zero on any FAIL or
# if fewer than the expected PASS lines appear.
set -u
cd "$(dirname "$0")/.."
AILANG="${AILANG:-ailang}"
EXPECTED_PASS=8

free_port() { python3 -c 'import socket;s=socket.socket();s.bind(("127.0.0.1",0));print(s.getsockname()[1]);s.close()'; }
PORT="$(free_port)"
DEAD_PORT="$(free_port)"   # nothing listens here: the transport-error case
LOG="$(mktemp -t mcp_client_serve.XXXXXX)"

"$AILANG" serve-api --port "$PORT" --bind 127.0.0.1 --mcp-http tests/fixture/mcp_tools.ail >"$LOG" 2>&1 &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null; wait "$SERVER_PID" 2>/dev/null; rm -f "$LOG"' EXIT

for _ in $(seq 1 60); do
  curl -sf "http://127.0.0.1:$PORT/api/_health" >/dev/null 2>&1 && break
  sleep 0.5
done
if ! curl -sf "http://127.0.0.1:$PORT/api/_health" >/dev/null 2>&1; then
  echo "FAIL setup: serve-api did not come up on port $PORT"; tail -20 "$LOG"; exit 1
fi

OUT="$(MCP_URL="http://127.0.0.1:$PORT/mcp/" MCP_DEAD_URL="http://127.0.0.1:$DEAD_PORT/mcp/" \
  "$AILANG" run --caps IO,Net,Env --net-allow-http --net-allow-localhost --entry main \
  tests/serve_api_check.ail 2>&1)"
echo "$OUT" | grep -E '^(PASS|FAIL)'
pass=$(echo "$OUT" | grep -c '^PASS' || true)
fail=$(echo "$OUT" | grep -c '^FAIL' || true)
echo "serve_api_check: $pass passed, $fail failed (expected $EXPECTED_PASS passes)"
if [ "$fail" -ne 0 ] || [ "$pass" -ne "$EXPECTED_PASS" ]; then
  echo "$OUT" | grep -v -E '^(PASS|FAIL)' | grep -v '^20[0-9][0-9]/' | tail -20
  exit 1
fi
