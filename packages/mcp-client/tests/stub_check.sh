#!/usr/bin/env bash
# Integration check: sunholo/mcp_client against tests/stub_mcp_server.py, a
# strict stateful MCP stub on a free loopback port. The token is a throwaway
# random value generated here; it is passed through the environment only.
set -u
cd "$(dirname "$0")/.."
AILANG="${AILANG:-ailang}"
EXPECTED_PASS=8

PORT="$(python3 -c 'import socket;s=socket.socket();s.bind(("127.0.0.1",0));print(s.getsockname()[1]);s.close()')"
STUB_TOKEN="throwaway-$(python3 -c 'import secrets;print(secrets.token_hex(12))')"
export STUB_TOKEN

python3 tests/stub_mcp_server.py "$PORT" &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null; wait "$SERVER_PID" 2>/dev/null' EXIT
for _ in $(seq 1 40); do
  python3 -c "import socket;socket.create_connection(('127.0.0.1',$PORT),1)" 2>/dev/null && break
  sleep 0.25
done

OUT="$(STUB_URL="http://127.0.0.1:$PORT/mcp/" \
  "$AILANG" run --caps IO,Net,Env --net-allow-http --net-allow-localhost --entry main \
  tests/stub_check.ail 2>&1)"
if echo "$OUT" | grep -q "$STUB_TOKEN"; then
  echo "FAIL the token appeared in the program's output"; exit 1
fi
echo "$OUT" | grep -E '^(PASS|FAIL)'
pass=$(echo "$OUT" | grep -c '^PASS' || true)
fail=$(echo "$OUT" | grep -c '^FAIL' || true)
echo "stub_check: $pass passed, $fail failed (expected $EXPECTED_PASS passes); token absent from output"
if [ "$fail" -ne 0 ] || [ "$pass" -ne "$EXPECTED_PASS" ]; then
  echo "$OUT" | grep -v -E '^(PASS|FAIL)' | grep -v '^20[0-9][0-9]/' | tail -20
  exit 1
fi
