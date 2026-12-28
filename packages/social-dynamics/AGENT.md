# sunholo/social_dynamics

Experimental 0.5.0 (unpublished; publication requires separate explicit authorization). Public exports are pure. Package IO ceiling is solely for
private `_smoke.ail`; no provider, wall clock, disk, game or hidden RNG access.

Start with `engine.init(config, actors, resources)`. Supply trusted deterministic
`Policies` with the config's stable authority/appraisal IDs. Use
`proposals.apply(config, policies, state, authenticatedPrincipal, trustedSource,
proposal)`, `relationships.deliver(..., Host, delivery)` and
`engine.advance(..., targetTick, boundaryBudget)`. Generated text is not principal
or source authentication. Only four offer/request operations are AI-permitted;
assignment/relief/consent decisions require an explicit authored/actor source.

Errors leave the incoming state unchanged. Exact accepted retries are no-ops,
including after expiry/revision change. Altered ID reuse fails. Generated inputs
cannot create raw effects/resources. Authority is configured, not universal.
`appraisalContext` returns only observer attributes/values/outgoing relationships
and evidence they know. Appraisal effects can modify only that observer's indicators
and outgoing relationships. Authorship grants evidence to its author without a
reaction; only host-validated delivery grants another observer knowledge.

Freeze the full Config and policy implementations for the session. The state keeps
its canonical config snapshot; same-ID config changes fail. Policy ID equality
cannot detect a host dishonestly replacing a function implementation. This is a
trusted host seam, not a callback sandbox. Exported low-level helpers (effects,
task/condition transitions) are for the trusted engine, not generated input.

All numbers are bounded +/-1,000,000,000; times/costs/capacities are nonnegative.
Strict IndicatorDelta never clamps. BoundedIndicatorDelta explicitly saturates a checked result at configured bounds; it refuses invalid current indicator state, unknown references and numeric overflow. Adding this ADT arm requires exhaustive consumers to update. Material available+reserved+consumed equals initial+inbound-outbound.
Accept reserves once; discrete project completion consumes configured amount and
returns the rest; stop returns unused reservation. Work allocations are concurrent
rate limits. `tasks.progress` derives checked allocation*elapsed ticks. This is
project accounting, not a substitute for ship physics or conserved ship mass.

One clock per session. Order is due tick, task-before-condition phase, then ID.
Durations >=1, recovery at next tick, cooldown then fresh entry-duration timer.
Reevaluate conditions after init, apply, delivery and every committed boundary.
Use separate sessions for external clocks; the host supplies causally received
inputs and maps their times. Partition equivalence applies only without inputs
between partitions. Pending accepts only continue/host abort; Blocked retains
prior committed boundaries and reports the failure. Never claim target reached.

Every collection is capped with no eviction. Examples use actors128, tasks64,
commitments64, reliefs64, evidence512, knowledge2048, accepted4096, operations16,
effects16, text4096 and wire65536. Config limits are positive <=1,000,000.
Indicator definitions, per-actor attributes/values/indicators, resource accounts,
rules and recipe costs/effects use the effects cap; recipes use tasks cap;
relationships use knowledge cap. Completed task IDs and accepted bodies remain.
Exhausted immutable retention requires a new session; save/reload migration and
century-long unbounded campaigns are outside this experimental release.

Wire `social_proposal/1` rejects unknown/repeated fields, fractions, unknown variants,
duplicate ID sets and trailing garbage. Canonical encoders sort ID collections,
preserve operation/event/effect order, and escape via std/json. State is a diagnostic
recording, not a validated deserialization API. Record initial config/policy IDs,
actors/resources and host input order for replay; external archive retains full log.

Run `make -f examples/social-dynamics/Makefile validate AILANG=/absolute/ailang`
from the repository root. See README and validation evidence. Run package tests and
source inline tests separately; report actual skips and runtime-only contracts.
Never publish without separate explicit authorisation.

Public module paths:

```ailang
import pkg/sunholo/social_dynamics/model (Config, State, Policies, Proposal)
import pkg/sunholo/social_dynamics/engine (init, advance, continueAdvance, abortAdvance)
import pkg/sunholo/social_dynamics/proposals (apply)
import pkg/sunholo/social_dynamics/relationships (deliver, appraisalContext)
import pkg/sunholo/social_dynamics/indicators (knows)
import pkg/sunholo/social_dynamics/tasks (progress)
import pkg/sunholo/social_dynamics/conditions (reevaluate)
import pkg/sunholo/social_dynamics/wire (decodeProposal, encodeState, encodeEvents)
import pkg/sunholo/social_dynamics/personality (initialize, beginMajor, receiveInteraction, advance)
import pkg/sunholo/social_dynamics/influence (Net, Sourced, SettleStatus, Converged, CapReached, Settled, scale, rowStochastic, coupled, withSources, similarityWeights, step, settle, weighted, gain, hit, decay, halfLifeTable)
```

Implementation clarification: partition equivalence covers successfully completed advances without intervening inputs. Blocked runs preserve the last committed boundary or idle advance; their retained tick can differ if a prior partition committed an idle time before the failure. They must preserve the same successful effects/event order and failing item, not falsely report the target reached. Generated outcome evidence uses reserved IDs `event-<sequence>`; initial/authored evidence may not use that prefix. Task/condition outcome evidence grants no automatic actor knowledge.

## Personality responses (0.3.0)

`personality` is a pure sidecar: initialize a complete five-trait baseline, accept
Host receipts for FirstContact/Loss/DeepTime/Betrayal, then advance against the
simulation clock. Major receipts set targets without an immediate change; at most
one point per trait per turn moves toward targets within baseline ±20 and 0..100.
Support/Conflict/Neutral interactions only influence an existing 20-turn response.
Targets are authored experimental rules, not a scientific claim or moral reward.
The calling host must verify actual observer knowledge, freeze perceived source,
and retain the sidecar in journals; supplying a Receipt alone is not authentication.
History retains at most128 receipts with no eviction; duplicates are exact and
idempotent, changed bodies or rewind fail. Keep current attributes in later
appraisal/AI context. No captain inference or personal-value drift is included.

## Group influence (0.5.0)

`influence` is a pure, session-free integer-ppm module (`S = 1,000,000`) for
Friedkin-Johnsen and DeGroot group opinion dynamics. It is completely
independent of the session engine: no `Config`, `State`, tick clock, retention
caps, `relationships.deliver`, or `appraisalContext`, and no century-long
campaign ceiling.

Minimal use: `let net = coupled(w) in let res = settle(net, u, u, 64) in weighted(p, res.x)`.

- **Numeric domain:** Separate from the session engine's `+/- 1,000,000,000` limit.
  All probabilities, weights, opinions, anchors, powers, `cut`, `self`, and
  `cap` are ppm integers in `[0, 1000000]`; appraisal `r` is signed in
  `[-1000000, 1000000]`. Intermediates use signed 64-bit integers on the pinned
  arm64 evaluator and VM; 1..15 agents including virtual sources is the §4.3
  sizing envelope, with overflow-safe helpers and no artificial 15-agent cap.
- **Floor and tie-breaking:** `step` floors `dot(row, x) / S` before mixing
  `(lambda[i] * mean + (S - lambda[i]) * u[i]) / S`; `weighted` floors once
  after the full dot. `gain(v, g, r)` floors nonnegative changes before
  adding/subtracting: `v + g*r*(S-v)/(S*S)` for `r >= 0`, `v - g*(-r)*v/(S*S)`
  for `r < 0`; `hit(v, h) = v - h*v/S = gain(v, h, -S)`. Largest-remainder
  apportionment (`rowStochastic`, `similarityWeights`, `withSources`) ranks
  remainders descending and breaks ties by lowest original column index `j`,
  never awarding to excluded cells.
- **Sources and errors:** `withSources(net, u, x, values, weights, cap)` takes
  `u`, `x`, source `values`, per-agent `n x m` absolute `weights`, and `cap` in
  that exact order. It requires a valid coupled stochastic `net`, enforces
  row sum `<= floor(cap * (S - w_ii) / S)` per row before accumulation, keeps
  `w_ii` and `lambda_i` unchanged, rescales in-world off-diagonals to
  `B_i - R_i`, appends `values` to both `u` and `x`, and appends stubborn rows
  (`w = S` on diagonal, `lambda = 0`). Returns `Err` on invalid/uncoupled `net`,
  dimension mismatch, negative weight, out-of-range ppm/`cap`, or cap excess.
  `rowStochastic` returns `Err` on `[]`, an empty row, any negative entry, a
  zero-sum row, or sum overflow.
- **Cycles and cap boundary:** Integer flooring can leave a coupled network in a
  cycle (SD-17) or produce start-dependent fixed points (SD-3). `settle` returns
  `Converged` iff an unchanged step is observed within the `cap` budget
  (`rounds < cap` and `step(net, u, res.x) == res.x`). `CapReached` means all
  `cap` evaluations changed `x` (`rounds == cap`, `res.x == x_cap`, even if
  `x_cap` is itself fixed; `cap = 0` always returns `CapReached`).
- **Decay:** `decay(v, days, halfLifeDays)` requires `v in [0, S]`, `days >= 0`,
  `halfLifeDays >= 1`, returns `0` immediately when `days / halfLifeDays >= 20`
  without evaluating a shift, and uses overflow-safe 8-bit fractional indexing
  into `halfLifeTable()`.
- **Verification & limitations:** Tests in `influence_test.ail` and `_smoke.ail`
  pass identically on the interpreter and `--strict-bytecode` VM, and
  `_smoke.influenceDigest` matches byte-for-byte across both engines and passes
  `--verify-contracts` on the evaluator. `ailang test` does not execute runtime
  contracts (and full directory discovery skips auto-generated properties for
  custom record parameters and constrained list preconditions). Z3 (`ailang
  verify`) proves `scale`, `gain`, and `hit` (3/12 verified, 0 refuted), while
  recursive list/table contracts hit bounded unrolling or unsupported encoding
  and `Net.lambda` / tuple matches hit AILANG v1.0.0 SMT-LIB emitter errors;
  every contract invariant is explicitly asserted in named tests on both engines.
