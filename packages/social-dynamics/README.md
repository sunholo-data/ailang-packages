# Social dynamics experiments

A reusable pure AILANG kernel for emergent social situations. Host configuration
defines indicators, resource accounts, recipes, conditions and authority/appraisal
policies. There is no global moral score or prescribed ideal state.

The first experiments explore a captain choosing maintenance/rest, alien research
collaboration, or a smaller negotiated promise. A community repair/gathering example
uses the same public API without requiring ships, captains or OCEAN attributes.
These are tunable examples, not final game balance or human psychology claims.

From the monorepo root, with AILANG v1.0.0 (`>=0.52.0`):

```sh
make -f examples/social-dynamics/Makefile deps AILANG=/absolute/path/to/ailang
make -f examples/social-dynamics/Makefile experiment SCENARIO=ship POLICY=care AILANG=/absolute/path/to/ailang
make -f examples/social-dynamics/Makefile experiment SCENARIO=ship POLICY=collaboration AILANG=/absolute/path/to/ailang
make -f examples/social-dynamics/Makefile experiment SCENARIO=ship POLICY=renegotiate AILANG=/absolute/path/to/ailang
make -f examples/social-dynamics/Makefile experiment SCENARIO=community POLICY=repair AILANG=/absolute/path/to/ailang
make -f examples/social-dynamics/Makefile experiment INPUT=/absolute/session.ndjson AILANG=/absolute/path/to/ailang
```

No Godot build, GPU, game assets, registry publication or live model call. The runner
uses only IO. Make prints distinct domain outcomes and saves the complete canonical
state/event trace to `.ailang/state/social-experiments/latest.ndjson`. Use
`examples/social-dynamics/run.sh interpreter recording.ndjson` for raw output or
`ENGINE=vm` for strict bytecode. Dependencies are local; regenerate locks after moving.

Edit the example Config/policies and start a new run to experiment with rules. Edit
recordings to change offers, assignments, promises and received evidence. Dynamic AI
can later provide the same supported proposal grammar; this sprint runs recorded
proposals only. AI cannot grant itself authority, broadcast hidden knowledge, invent
resources or choose arbitrary trust rewards.

Read [AGENT.md](AGENT.md) for API contracts and explicit retention limits, and the
[runner guide](../../examples/social-dynamics/README.md) for commands and input format.
The package is experimental (0.5.0 is not yet published; publication requires explicit authorization). Game integration, live generation,
visibility of captain KPIs and final refusal/authority rules remain subsequent work.

Opt-in `BoundedIndicatorDelta(actor, indicator, delta)` performs checked addition and saturates to configured indicator bounds. Strict `IndicatorDelta` retains rejection outside bounds. Unknown references, invalid current indicator state and numeric overflow remain errors, and appraisals can affect only their observer. The new effect encodes as `bounded_indicator_delta`; existing tags remain unchanged.

### Gradual personality experiment

Import `personality` alongside `model`. `initialize(actor, fiveOCEANValues, tick)`
returns baseline/current response state. `beginMajor(p, {receipt, kind:FirstContact})`
sets an individual target without changing traits. `advance(p, tick+1)` moves each
trait by at most one point; `receiveInteraction` can modify a currently active
response but ordinary dialogue never starts drift. Use validated received evidence,
not generated prose, to construct receipts. The independent crew-watch lab provides
a complete example with explicit scenario reports and development inspection.

### Group influence (`sunholo/social_dynamics/influence`, 0.5.0)

`influence` is a pure, session-free integer-ppm (`S = 1,000,000`) Friedkin-Johnsen / DeGroot group-influence module. It does not use session state, clocks, retention caps, `relationships.deliver`, or `appraisalContext`, and runs identically on the interpreter and `--strict-bytecode` VM.

```ailang
import pkg/sunholo/social_dynamics/influence (coupled, settle, weighted, withSources, gain, hit, decay)

let net = coupled([[600000, 400000], [200000, 800000]]) in
let u = [900000, 100000] in
let res = settle(net, u, u, 64) in
weighted([700000, 300000], res.x)
```

- **Numeric domain:** Separate from the session engine's `+/- 10^9` limit. Uses ppm `[0, 1000000]` (signed `r` in `[-1000000, 1000000]`) with signed 64-bit intermediates (`1..15` agents including virtual sources is the planned safety envelope, with overflow-safe helpers for larger inputs).
- **Floor and tie-breaking:** `step` floors `dot(row, x) / S` before mixing; `weighted` floors once after the dot; `gain` floors nonnegative deltas before adding/subtracting; `hit(v, h) = v - (h * v) / S = gain(v, h, -S)`. Largest-remainder apportionment (`rowStochastic`, `similarityWeights`, `withSources`) awards leftover ppm to highest remainders, breaking ties by lowest original column index `j`.
- **Sources & errors:** `withSources(net, u, x, values, weights, cap)` enforces a caller-chosen off-diagonal cap `floor(cap * (S - w_ii) / S)`, preserves `w_ii`/`lambda_i`, appends `values` to both `u` and `x`, and adds stubborn rows (`lambda = 0`). Returns `Err` on uncoupled/invalid `Net`, mismatched dimensions, out-of-range ppm/`cap`, negative weights, or cap excess. `rowStochastic` returns `Err` on an empty matrix, empty row, negative entry, zero-sum row, or sum overflow.
- **Cycles & cap boundary:** Integer flooring can produce cycles (e.g. SD-17). `settle` returns `Converged` iff an unchanged step is observed within `cap` evaluations (`rounds < cap` and `step(net, u, res.x) == res.x`), and `CapReached` iff all `cap` evaluations changed `x` (`rounds == cap`, returning exact `x_cap`; `cap = 0` always returns `CapReached`).
- **Decay:** `decay(v, days, halfLifeDays)` uses the 256-entry `halfLifeTable()`, clamps `days / halfLifeDays >= 20` to `0` without evaluating a shift, and computes the fractional index safely across full int64 inputs.
- **Testing & verification:** Run `ailang test --package .`, `ailang test --strict-bytecode --package .`, `ailang test _smoke.ail`, and byte-parity on `_smoke.influenceDigest` (`--strict-bytecode` vs interpreter) plus `--verify-contracts` on evaluator. Note that `ailang test` does not execute runtime contracts, and Z3's `ailang verify` reports `bounded_unrolling_inconclusive` / `unsupported_encoding` / `verifier_error` (including SMT-LIB keyword collision on `Net.lambda`) on recursive/record contracts, so all contracts are also explicitly asserted in `influence_test.ail`.
- **Test scope (0.5.0):** The influence rule is tested here by SD-1..SD-8, SD-10..SD-13b, and SD-17..SD-19. SD-9, SD-14, SD-15, and SD-16 exercise the game kernel that consumes this rule (Stapledon's Voyage world minds WM1/WM2) and will be added with that kernel, per owner ruling D-215 (2026-12-18), amending D-210.
