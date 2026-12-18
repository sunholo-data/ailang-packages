# Changelog

## 0.5.0

Add pure, session-free integer-ppm group influence in `sunholo/social_dynamics/influence` (`S = 1,000,000`):
- **Network construction & apportionment:** `scale`, `rowStochastic`, `coupled`, `similarityWeights`, and `withSources` (stubborn virtual agents with caller-chosen off-diagonal cap enforcement, largest-remainder apportionment breaking equal-remainder ties by lowest column index).
- **Bounded iteration & support:** `step`, `settle` (`Converged` iff an unchanged step is observed within budget; `CapReached` returns exact `x_cap` with `rounds == cap`, handling integer cycles deterministically), and `weighted`.
- **Appraisal & half-life decay:** `gain`, `hit`, `halfLifeTable` (256-entry table), and clamped `decay` (`whole >= 20` returns `0` without evaluating a shift, overflow-safe fractional indexing over signed 64-bit integers).
- **Verification:** verified for bit-exact parity across interpreter and `--strict-bytecode` VM, plus pure `_smoke.influenceDigest`. All existing 0.4.1 modules, exports, and tests are unchanged.

The influence rule is tested here by SD-1..SD-8, SD-10..SD-13b, and SD-17..SD-19. SD-9, SD-14, SD-15, and SD-16 exercise the game kernel that consumes this rule (Stapledon's Voyage world minds WM1/WM2) and will be added with that kernel; publication of 0.5.0 with this test set was authorised by the owner's ruling D-215 (2026-12-18), amending D-210.

## 0.4.1

Encode each element once when sorting canonical JSON collections. This reduces
work in `encodeConfig` and `encodeState` while preserving their byte output.

## 0.4.0

The host can halt running work. `tasks.halt(config, state, Host, task, reason)`:
- **Who and what:** host only, and only a Working task.
- **Effect:** the task's reservation is released with nothing consumed, as
  for released relief, and the task is Stopped at the current tick.
- **Event:** a new `TaskHalted(task, reason)` event (`task_halted` on the
  wire).

Hosts use it when the world takes away capacity that running work holds; the
crew host uses it when crew argue over lost ship capacity. Everything else is
unchanged.

## 0.3.0

Add a pure personality sidecar with receipt-bound major-event responses. OCEAN
traits move only over simulation time, at most one point per trait per turn,
within individual baseline and world bounds. Ordinary perceived interactions
can influence an active response but cannot initiate one. Exact retries are
idempotent; altered receipts, rewinds and full retention return typed errors.

## 0.2.0

Breaking: Effect adds opt-in BoundedIndicatorDelta. Checked arithmetic and reference/observer ownership gates remain; only a valid configured indicator result saturates at its bounds. Existing IndicatorDelta and wire tags are unchanged.

## 0.1.0

Experimental pure social dynamics kernel: bounded domain indicators, directed
relationships and evidence-gated appraisal, explicit project offers/assignments,
conserved materials and work allocations, individual commitment consent, hysteresis
conditions, deterministic scheduling/continuations, immutable configuration,
atomic proposals and strict canonical recordings. Standalone ship and community
experiments live in `examples/social-dynamics`. No provider calls or game coupling.
