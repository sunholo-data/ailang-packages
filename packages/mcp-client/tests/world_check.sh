#!/usr/bin/env bash
# Integration check B (TST-PLELH-13) against a live ailang-worldd on loopback.
# Without WORLD_SESSION: 2 checks (401 on connect and on tools/list).
# With WORLD_SESSION set to a minted session token (attended; never printed):
# a 3rd check that tools/list includes workspace-exec. Never mints a session.
set -u
cd "$(dirname "$0")/.."
AILANG="${AILANG:-ailang}"
URL="${WORLD_MCP_URL:-http://127.0.0.1:7644/mcp/}"
if [ -n "${WORLD_SESSION:-}" ]; then EXPECTED_PASS=3; else EXPECTED_PASS=2; fi

code="$(curl -s -o /dev/null -w '%{http_code}' -X POST "$URL" -H 'Content-Type: application/json' -d '{}' || true)"
if [ "$code" = "000" ]; then
  echo "SKIP world_check: no World daemon answering at $URL"; exit 0
fi

OUT="$(WORLD_MCP_URL="$URL" "$AILANG" run --caps IO,Net,Env --net-allow-http --net-allow-localhost \
  --entry main tests/world_check.ail 2>&1)"
if [ -n "${WORLD_SESSION:-}" ] && echo "$OUT" | grep -qF "$WORLD_SESSION"; then
  echo "FAIL the session token appeared in the program's output"; exit 1
fi
echo "$OUT" | grep -E '^(PASS|FAIL|SKIP)'
pass=$(echo "$OUT" | grep -c '^PASS' || true)
fail=$(echo "$OUT" | grep -c '^FAIL' || true)
echo "world_check: $pass passed, $fail failed (expected $EXPECTED_PASS passes)"
if [ "$fail" -ne 0 ] || [ "$pass" -ne "$EXPECTED_PASS" ]; then
  echo "$OUT" | grep -v -E '^(PASS|FAIL|SKIP)' | grep -v '^20[0-9][0-9]/' | tail -20
  exit 1
fi
