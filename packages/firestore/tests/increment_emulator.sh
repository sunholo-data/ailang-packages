#!/usr/bin/env bash
# incrementFields is atomic under concurrent writers, proven on the Firestore
# emulator (no GCP project, no credentials). Also checks billing-store's
# incrementUsage/incrementDailyUsage write where getUsage reads.
#
#   K processes each increment one counter N times at once. Pass iff
#     - the final count is exactly K*N (no update lost), and
#     - the K*N post-increment values returned are exactly 1..K*N, each once
#       (every caller saw a distinct value: this is what makes "increment, then
#       refuse if over the limit" a sound quota check).
#   Control: the same load as read-then-setDoc must LOSE updates. If it does
#   not, the run was not concurrent enough to prove anything, and we fail.
#
# Needs: gcloud with cloud-firestore-emulator (and Java), ailang.
#   gcloud components install cloud-firestore-emulator
# Usage: bash packages/firestore/tests/increment_emulator.sh [K] [N]
# (Wait on the probe pids only: a bare `wait` also waits for the emulator.)
set -uo pipefail
cd "$(dirname "$0")/emulator"
K="${1:-8}"; N="${2:-25}"; PORT="${FIRESTORE_EMULATOR_PORT:-8695}"
export GOOGLE_CLOUD_PROJECT=demo-increment FIRESTORE_EMULATOR_HOST="127.0.0.1:${PORT}"
# gcloud's wrapper does not stop the Java emulator when killed: stop the listener.
EMU=""; WORK="$(mktemp -d)"
stop_emu() { [ -n "$EMU" ] && kill "$EMU" 2>/dev/null; lsof -tiTCP:"$PORT" -sTCP:LISTEN 2>/dev/null | xargs kill 2>/dev/null; rm -rf "$WORK"; }
trap stop_emu EXIT

# macOS ships a /usr/bin/java stub that fails without a JDK; use Homebrew's keg-only one.
java -version >/dev/null 2>&1 || for j in /opt/homebrew/opt/openjdk/bin /usr/local/opt/openjdk/bin; do
  [ -x "$j/java" ] && export PATH="$j:$PATH" && break; done
command -v gcloud >/dev/null || { echo "gcloud not found (needs cloud-firestore-emulator)"; exit 2; }
curl -s --max-time 2 "http://127.0.0.1:${PORT}/" >/dev/null 2>&1 && { echo "port ${PORT} is already in use; set FIRESTORE_EMULATOR_PORT"; exit 2; }
gcloud emulators firestore start --host-port="127.0.0.1:${PORT}" --quiet >"$WORK/emu.log" 2>&1 &
EMU=$!
for _ in $(seq 60); do curl -sf --max-time 2 "http://127.0.0.1:${PORT}/" >/dev/null 2>&1 && break; sleep 1; done
curl -sf --max-time 2 "http://127.0.0.1:${PORT}/" >/dev/null 2>&1 || { echo "emulator did not start:"; tail -5 "$WORK/emu.log"; exit 2; }

probe() { PROBE_MODE="$1" PROBE_DOC="$2" PROBE_N="$3" ailang run --entry main --caps IO,Net,FS,Env \
            --net-allow-http --net-allow-localhost probe.ail 2>/dev/null; }

FAIL=0
pids=(); for i in $(seq "$K"); do probe atomic atomic "$N" > "$WORK/a$i" & pids+=($!); done; wait "${pids[@]}"
pids=(); for i in $(seq "$K"); do probe rmw rmw "$N" > "$WORK/r$i" & pids+=($!); done; wait "${pids[@]}"

errs=$(cat "$WORK"/a* "$WORK"/r* | grep -c '^ERROR' || true)
final=$(probe read atomic 0 | sed -n 's/^COUNT //p')
want=$((K * N))
distinct=$(cat "$WORK"/a* | sed -n 's/^VALUE //p' | sort -n | uniq | tr '\n' ' ')
expect=$(seq "$want" | tr '\n' ' ')
rmw=$(probe read rmw 0 | sed -n 's/^COUNT //p')
qdocs=$(probe query - 0)
usage=$(probe usage - 0)

[ "$errs" = 0 ] && echo "ok   no request errors" || { echo "FAIL $errs request errors:"; grep -h '^ERROR' "$WORK"/a* "$WORK"/r* | head -3; FAIL=1; }
[ "$final" = "$want" ] && echo "ok   atomic: final count $final = ${K}x${N}" || { echo "FAIL atomic: final count $final, want $want"; FAIL=1; }
[ "$distinct" = "$expect" ] && echo "ok   atomic: returned values are exactly 1..$want, each once" \
  || { echo "FAIL atomic: returned values are not 1..$want once each"; FAIL=1; }
[ -n "$rmw" ] && [ "$rmw" -gt 0 ] && [ "$rmw" -lt "$want" ] && echo "ok   control: read-then-set lost $((want - rmw)) of $want updates (the race is real here)" \
  || { echo "FAIL control: read-then-set reached ${rmw:-?}/$want; load was not concurrent, the atomic result proves nothing"; FAIL=1; }
[ "$qdocs" = "DOCS 2" ] && echo "ok   runQuery reaches the emulator too (2 probe docs)" || { echo "FAIL runQuery: ${qdocs:-no output}"; FAIL=1; }
[ "$usage" = "USAGE 2 2 2 2" ] && echo "ok   billing-store: period counter 3-1=2 seen by getUsage; day counter 2 in its own doc" || { echo "FAIL billing-store usage: ${usage:-no output} (want USAGE 2 2 2 2)"; FAIL=1; }
exit $FAIL
