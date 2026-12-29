#!/bin/sh
# One command: fetch the pinned tools and vectors, run every comparison, rewrite results/ and RESULTS.md.
# Needs uv, node with npm, curl, patch and shasum. Nothing is installed outside .cache/.
# ONE_AT_A_TIME=1 ./run.sh runs the parts one after another, for a busy machine.
set -eu
cd "$(dirname "$0")"
WYCHEPROOF=cb2308fa39a7451e03405ef4796d62dc9924d82d
get() { [ -s "$2" ] || { mkdir -p "$(dirname "$2")"; curl -fsSL --retry 2 -o "$2.part" "$1"; mv "$2.part" "$2"; }; }
mkdir -p .cache
# The official release, kept in .cache/ so that whatever ailang is installed here does not matter.
AILANG=1.8.0
case "$(uname -s)-$(uname -m)" in Darwin-arm64) A=darwin.arm64;; Darwin-*) A=darwin.x64;; *) A=linux.x64;; esac
if [ ! -x .cache/ailang-$AILANG/ailang ]; then
  for x in "" .sha256; do get "https://github.com/sunholo-data/ailang/releases/download/v$AILANG/$A.ailang.tar.gz$x" ".cache/ailang-$AILANG.$A.tar.gz$x"; done
  [ "$(shasum -a 256 < .cache/ailang-$AILANG.$A.tar.gz | cut -d' ' -f1)" = "$(cut -d' ' -f1 .cache/ailang-$AILANG.$A.tar.gz.sha256)" ] || { echo "ailang download: wrong checksum" >&2; exit 1; }
  mkdir -p .cache/ailang-$AILANG; tar xzf .cache/ailang-$AILANG.$A.tar.gz -C .cache/ailang-$AILANG
fi
PATH="$PWD/.cache/ailang-$AILANG:$PATH"; export PATH
case "$(ailang version | head -1)" in *"v$AILANG") ;; *) echo "wrong ailang: $(ailang version | head -1)" >&2; exit 1;; esac
[ -x .cache/venv/bin/python ] || uv venv -q --python 3.14.5 .cache/venv
uv pip install -q -p .cache/venv/bin/python -r requirements.txt
[ -d .cache/node/node_modules/semver ] || npm install --silent --prefix .cache/node semver@7.8.6
for f in aes_gcm ed25519 hkdf_sha256 hmac_sha256 hmac_sha512 json_web_crypto json_web_key json_web_signature pbkdf2_hmacsha256; do
  get "https://raw.githubusercontent.com/C2SP/wycheproof/$WYCHEPROOF/testvectors_v1/${f}_test.json" ".cache/wycheproof/${f}_test.json"
done
get https://spec.commonmark.org/0.31.2/spec.json .cache/commonmark-0.31.2.json
if [ ! -d .cache/toml-test ]; then
  get https://github.com/toml-lang/toml-test/archive/refs/tags/v2.2.0.tar.gz .cache/toml-test.tgz
  mkdir .cache/toml-test; tar xzf .cache/toml-test.tgz -C .cache/toml-test --strip-components 1
fi
if [ ! -d .cache/botocore ]; then
  get https://github.com/boto/botocore/archive/refs/tags/1.45.8.tar.gz .cache/botocore.tgz
  mkdir .cache/botocore; tar xzf .cache/botocore.tgz -C .cache/botocore --strip-components 1 botocore-1.45.8/LICENSE.txt botocore-1.45.8/tests/unit/auth/aws4_testsuite
fi
# The files themselves are checked, not the archives: GitHub may repack those.
sums() { find .cache/wycheproof .cache/commonmark-0.31.2.json .cache/toml-test/tests .cache/botocore/tests -type f | LC_ALL=C sort | while IFS= read -r f; do shasum -a 256 "$f"; done | shasum -a 256 | cut -d' ' -f1; }
[ "$(sums)" = "$(cat vectors.sha256)" ] || { echo "The downloaded vectors are not the recorded ones (vectors.sha256)." >&2; exit 1; }
rm -rf results; mkdir results .cache/log 2>/dev/null || true
pids=; bad=0
part() {
  log=".cache/log/$(basename "$1" .py)-${2:-all}.txt"
  if [ -n "${ONE_AT_A_TIME:-}" ]; then .cache/venv/bin/python "$@" > "$log" 2>&1 || bad=1
  else .cache/venv/bin/python "$@" > "$log" 2>&1 & pids="$pids $!"; fi
}
part security.py; part suites.py
part numeric.py distributions; part numeric.py special_math timeseries ode; part numeric.py hypothesis stats_desc optimize
part numeric.py signals linalg survival; part numeric.py glm learning; part tools.py
for p in $pids; do wait "$p" || bad=1; done
[ $bad = 0 ] || { echo "A part stopped with an error; see .cache/log/." >&2; exit 1; }
.cache/venv/bin/python report.py
