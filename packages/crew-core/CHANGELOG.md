# Changelog

## 0.8.1

Fix: **contracts for the cohort-network exports**. Nine functions added in
0.8.0 had none, so `ailang pkg quality --strict` refused the package
(`PUB011`). No signature or result changes, so callers need no edits.
`[release] kind` is `breaking` by the measure only: the registry counts a
contract added to a published export as a changed contract (`PUB025`).

- `settleCap`: at least one round. `selfFloorPpm`, `contactSelfPpm`,
  `contactTwinPpm`: a contact row passes the self floor, and self plus twin
  fit in one row.
- `bandCentrePpm`, `trustBandOfPpm`: a value's band is the one whose bounds
  hold it, and the centre of a band maps back to that band.
- `trustOpinionPpm`: the anchor for an empty cohort; otherwise between the
  lowest and highest band centre (for four counts from 0 to 10^12).
- `noInfluence`: the population's ids in order, and the identity matrix.
- `trustTargets`: one band, `0..3`, for each cohort.

## 0.8.0

Feature: **cohorts sway each other** (`cohorts.driftWith`, LL-6, D-208; pure,
additive over 0.7.0). Every 0.7.0 export keeps its signature and returns the
same bits; `drift`, `yearsTo` and `yearsToTrusting` are unchanged. Depends on
`sunholo/social_dynamics` 0.5.0 (`influence.coupled` and `influence.settle`,
reusing one copy of the Friedkin–Johnsen maths).

- **Types:**
  - `CohortNet = {ids: [string], w: [[int]]} deriving (Eq)`: listening weight
    matrix in ppm (`S = 1,000,000`), keyed by cohort id so generation splits
    never silently misalign rows.
  - `NetError` (`deriving (Eq)`): fail-closed validation causes, checked in
    order before any week drifts — `ShapeMismatch(int, int)`,
    `DuplicateCohort(string)` (population ids first, then net ids, always
    checked with no fast-path exception), `MissingCohort(string)`,
    `UnknownCohort(string)`, `BadRowLength(string, int)`,
    `NotStochastic(string)` (entry bounds `[0, 1000000]` checked before row sum
    to prevent int64 wrap-around), and `SelfBelowFloor(string, int)` (floor
    `200,000`). Callers must propagate `Err`; nothing falls back to `drift`.
- **Constants and band helpers:** `settleCap() = 64`, `selfFloorPpm() = 200000`,
  `contactSelfPpm() = 600000`, `contactTwinPpm() = 200000`, `bandCentrePpm(b)`
  (`875000`, `625000`, `375000`, `125000`, clamped to `0..3`),
  `trustBandOfPpm(v)` (`>= 750000 -> 0`, `>= 500000 -> 1`, `>= 250000 -> 2`,
  else `3`), and `trustOpinionPpm(c, anchor)` (mean band in ppm, or `anchor`
  when the cohort is empty).
- **Networks:**
  - `noInfluence(p) -> CohortNet`: identity matrix in population order. On
    every population with unique cohort ids, `driftWith(..., noInfluence(p))`
    reduces to `Ok(drift(...))` bit for bit.
  - `contactNet(p) -> CohortNet`: total position-based Design network — self
    `600,000`, founder/`-shipborn` twin `200,000` (or `400,000` when the only
    contact), remaining budget apportioned by headcount over other adult
    cohorts with people (`apportion`, largest remainder, ties to lowest index);
    empty cohorts receive `0` contact weight; **children listen to adults but
    never speak** (`0` in the `children` column of every adult row).
- **Targets and weekly drift:**
  - `trustTargets(p, signals, short, net) -> Result[[int], NetError]`: settled
    trust target bands in population order for pre-confirm UI previews (D-21).
  - `driftWith(p, day, signals, short, net) -> Result[Population, NetError]`:
    settles cohort trust targets once per week boundary (`settle(..., 64)`,
    using the resulting `x` for both `Converged` and `CapReached`) and drifts
    trust toward them at the existing rate and shift keys. **Mood is unchanged**
    (stays off the network so birth calm shares and unrest pressure are
    untouched). Takes no virtual agents.
- **Properties and cost:** with `contactNet` (self `600,000`, `lambda = 0.4`),
  influence moves a target by **at most one band** (`<= 157,895` ppm). Measured
  on strict VM: 16-cohort settle averages 13.4 rounds (max 15; 6,994 rounds over
  520 deterministic starts), adding about +1.27 ms/week at 16 cohorts and
  +0.40 ms/week at 8 cohorts.
- Pins the published sunholo/social_dynamics 0.5.0 (registry), replacing the development path dependency.

## 0.7.0

Feature: **births can follow trust in the captain** (opt-in; Mark, attended
2026-12-14: "births I guess should match the mood of the people").

- `cohorts.yearsToTrusting(p, year, short)`: the yearly step with births
  weighted by the share of adults who trust the captain (high or fair) as
  well as by the calm share. Adults who have lost faith in the ship's
  leadership defer children as the strained and breaking already do; the
  policy's rate stays the ceiling. Deaths, ageing, splits and tension are as
  in `yearsTo`, which is unchanged byte for byte.
- `cohorts.birthOdds(p, trustWeighted) -> BirthOdds`: what sets this year's
  births, for a host to show: fertile adults, the policy's rate per mille,
  the calm and (weighted) trusting shares per mille.
- Grounding (direction, not numbers): fertility falls with insecurity and
  stress and is lower where trust in institutions is low (Sobotka, Skirbekk
  & Philipov 2011; Comolli 2017; Aassve, Billari & Pessin 2016; Aassve,
  Le Moglie & Mencarini 2021).

## 0.6.1

Use social_dynamics 0.4.1 for canonical JSON sorting. Read cohort list
elements with std/list.nth and preserve the zero default for missing indices.
The minimum supported AILANG version for this release is 0.56.1.

Correct contracts for trait deltas, resource withdrawals, duty labels and
scenario getters. The functions still return the same values. Add tests
for the verifier's counterexamples.

## 0.6.0

Feature: **stand down at the check-in.** Mark's ruling (attended 2026-10-16,
"a is fine"): at each auto-run check-in, a crew member under strain may ask
to stand down, working or not. On 0.5.1 a 10-year monthly auto-run never
asked once, because Stapledon's jobs last 2 to 3 days and project agreements
fall due after 20. Design: `design_docs/planned/crew-core-0.6-stand-down.md`
(OQ1–OQ4 answered as recommended, 2026-10-16).

- **Host: the duty check-in** (`session.checkIn`, `resolveStandDown`; wire
  `check_in`, `resolve_stand_down`). The captain offers the worker's own rest
  recipe as task `sd-<id>` under a duty agreement `duty-<id>` due at the next
  tick and asks the worker (request `<id>`, phase `duty`: `carry_on`,
  `stand_down`, `defer`). `stand_down` is the worker's concern
  `standdown-<request>` to the captain; it opens no conversation issue.
  A grant has the worker accept the duty agreement, halts their running work
  (`stood_down`), starts the rest and reports `granted_stand_down`; a denial
  reports `denied_stand_down`. Refused below the cooperation floor
  (`host_policy.cooperative`, now exported). Archiving folds the subjects as
  a lapsed offer or finished rest.
- **Outcomes** (`codec`): `GrantedStandDown` +4 and `DeniedStandDown`
  −(2 + N/25), as relief; trust only, no stress (OQ2). The appraisal policy
  id `received-outcome-v1` is unchanged.
- **Policy phase `duty`.** Rules may name phase `duty`. Without any, a duty
  request borrows the working weights: `carry_on` from `continue`,
  `stand_down` from `request_relief`; the strain shift covers both. Existing
  policy files work unchanged.
- **Auto-captain step 2b.** Standing orders gain `stand_down` (`on`, the
  default, or `off`; `Orders.standDown`). At a cadence of 2 or more (OQ1) a
  strained crew member (the orders' stress or fatigue line, or
  overextended), not resting, not asked about relief this turn, without an
  open concern, at or over the cooperation floor and off cooldown gets a
  duty check-in; the `relief` order decides. Cooldown (OQ4), in
  `AutoState.raised`: 30 days after a granted rest ends, 90, 180, then 360
  after denials in a row. A stand-down handed to the player gets the same
  cooldowns: on resume the auto-captain reads the player's decision from the
  host's report `report-standdown-<id>` (one left to lapse counts as a
  denial). A duty offer never occupies the worker (`stale`), so
  the orders still assign after a denial. Acts `stand_down_asked` and
  `stand_down_decision`. New opt-in escalation rule `stand_down` (OQ3)
  hands the request to the player. `AutoState`, `Act`, `Escalated` and the
  escalation schema keep their shape.
- **Measured** (crew lab, last-messages-home, `--skip 3650 --cadence 30
  --archive 30 --concerns ask_advice`, seeds 1–2, AILANG v0.54.11):
  - consent: 27 and 29 stand-downs asked, all granted; orders: 17 and 14,
    all denied; 0 relief requests (as 0.5.1), 0 errors, live evidence at
    the end 23–28;
  - `stand_down: off` reproduces 0.5.1's skip lines byte for byte;
  - wall time 24.1 s (consent) and 24.6 s (orders) against 0.5.1's 20.8 s
    and 22.9 s on the Studio: 1.16× and 1.08×;
  - daily-cadence lab results unchanged (OQ1).
- **Tests:** `stand_down_test.ail` (11; 9 fail on 0.5.1), 3 policy inline
  tests, 1 codec test, 10 `auto_test` cases (including the denial backoff
  on ticks 1, 91, 271 and 631, and the cooldowns after a player's grant or
  denial under the `stand_down` rule). The 0.5.1 odd-turn relief test now runs
  with `stand_down: off`, since its strained idle worker would otherwise
  stand down at tick 0.

**Migration for a game** (Stapledon):
1. Pin `sunholo/crew_core = "0.6.0"`, then `ailang install` and `ailang lock`.
2. Count Acts `stand_down_asked` and `stand_down_decision` (label `granted`
   or `denied`) in the digest; moments: reply label `stand_down` is a relief
   moment (as `request_relief`).
3. Template lines for the reply labels `stand_down` and `carry_on`.
4. Full `Orders` record literals need `standDown`; `{ base | ... }` updates
   absorb it.
5. Re-record every crew fixture at a cadence of 2 or more (monthly skips);
   daily-cadence fixtures are unchanged.
6. AI replies: a duty request lists the new labels.
7. `hands_on.json` gains `{"kind":"stand_down"}`; `critical_only` decides by
   the standing order. After a `stand_down` stop, answer with
   `resolve_stand_down` and resume with the returned `AutoState`: the
   cooldown follows the player's decision (a lapsed one counts as denied).

## 0.5.1

Fix: the auto-captain's check-ins no longer depend on the caller's turn
numbers. Found by the stapledons-godot interlude sprint R2-INTERLUDE I2.

- **The bug.** `checkIn` asked working crew only on even turn numbers. The
  game decides on an absolute schedule: from tick 0 at cadence c, its
  decision turns are 1, 1+c, 1+2c, ..., and all of them are odd when c is
  even (D-76's monthly skip is cadence 30). So on that schedule nobody was
  ever asked about relief, and relief never happened.
- **The cadence now counts from the task's start** (`elapsed` = the session
  tick minus `Task.started`), not from turn numbers:
  - at a daily cadence, the captain checks in on the work's odd days
    (the day after it starts, then every other day). That is the old rate
    of one check-in every other day, with the phase set by the work rather
    than by the caller;
  - at a cadence of two days or more, the decision turns are already that
    far apart, so every decision turn after the start checks in.
- **No check-in on an expired agreement.** The host takes an ask only under
  a live project agreement, which falls due 20 days after the offer. The
  auto-captain now skips work whose agreement has fallen due instead of
  logging the host's `subject transition/expiry` refusal. Before the fix the
  even-turn rule hid this at monthly cadences; it is now reachable.
  - **Limit for monthly play:** work older than 20 days is never checked in
    with. At cadence 30 the first decision after a start is 30 days on, so a
    monthly cadence still asks about relief only if the agreement is
    extended (a host change, not part of this fix). Stapledon's work lasts
    2 to 3 days and ends long before the next monthly decision.
- **Tests (`auto_test.ail`):** decisions on odd turns only (cadence 10 from
  tick 0) check in on day 10 and a stressed worker asks for, and is
  granted, relief; at a daily cadence a 4-day job is checked in with on
  ticks 1 and 3 when started on tick 0, and 2 and 4 when started on tick 1;
  a monthly cadence over 64-day work logs no host errors. The first two fail
  on 0.5.0.
- Results at a daily cadence move: a job's check-ins can fall on different
  days than in 0.5.0, so seeded runs differ. The crew lab's random captain
  uses the same rule.

## 0.5.0

Resource units as data (Mark's repo-use review, 2026-10-15). The game had a
port of the crew lab's bubble table, made because the lab is never
published. The logic now lives here, and the table stays with each game's
scenarios.

- **New module `units`:** `UnitDef`, `UnitTable`, `Amount`, `Used`,
  `decodeUnits` (crew_units/1), `unitOf`, `allocate`, `lintPack`,
  `lintAgainstShip`, `usedOf`. It reproduces the game's port exactly: the same
  rounding and the same lint messages, word for word, for Stapledon's table.
  `decodeUnits` refuses a fractional `per` (std/json's `getInt` truncates).
  Tested on both engines and under the strict VM.
- **Contract fix:** `cohorts.years` gains the precondition its callers
  already meet (at most ten non-negative decade counts). Without it, the
  contract's sum claim was false for longer or negative lists. A generated
  property test found it.
- **Archiving no longer waits for the bank to fill.** An answered request
  stays in the bank for idempotent retries until it expires (one turn), and
  then can never be applied again. 0.4.x still counted it as holding its
  task, so with `keep` nothing answered was archived until the bank reached
  its limit of 64. Every request carries its crew member's visible evidence,
  so each auto-run decision grew with the session.
  - Found by the R2-CREW integration agent as step timeouts on a 1,201-tick
    leg: monthly decisions reached 750 ms.
  - Lab probe (last-messages-home, orders, cadence 30, keep 30), at day 300:
    evidence went from 203 to 23, knowledge from 332 to 32, tasks from 50 to
    5, and the bank from 60 to 6.
  - The cost per decision is now flat (about 21 ms to 730 days, where it
    grew from 20 to 64 ms), and a 292-day skip drops from 3.1 s to 1.7 s,
    with the same decisions.
  - `held` ignores expired bank entries, and archiving drops the bank
    entries of the tasks it archives. A retry of such an answer reports
    "unknown request", as for a bank entry that was already compacted.
  - New test: `archive_test` "answered work is folded away once its request
    expires". It fails on 0.4.1.
- Nothing else changes: the host wire, the journal and the saved recordings
  replay identically.

## 0.4.1

Auto-captain fixes for Stapledon's game profile (`watch-v3`). Found by the
R2-CREW integration agent and in the crew lab, 2026-10-14. The host wire is
unchanged (commands, journal records, outcome codes), and the saved
recordings replay identically.

- **Concerns no longer deadlock auto-play.** In 0.4.0, when a crew member
  replied with a concern, the auto-captain re-asked and re-offered the task
  every turn. The host refused each time, and nothing escalated: on the game's
  scenario, 130 errors in 30 days and 5 starts.
  - The auto-captain now never asks about or offers a task with an open
    concern; the worker waits on the captain.
  - New standing-order field `concerns`:
    - `escalate` (the default) raises `uncovered` once per opening of the
      concern;
    - an approach (`clear_scope`, `ask_advice`, `stage_plan`,
      `explain_priority`, `assert_authority`) replies once per concern with
      the host's suggested words, then hears the reconsideration. A concern
      reopened after that reply waits for its offer to lapse (20 ticks),
      and then the worker is offered work afresh.
  - An `uncovered` rule escalates even when the orders would reply.
  - Check-ins skip tasks with an open concern.
- **Moot concerns** (`session.moot`). A concern about a lapsed offer or about
  running work can no longer be answered. It no longer blocks offering that
  assignment again, and it no longer keeps the task from being archived.
- **Stuck guard.** The same host error (actor and text) three times in one
  `advanceAuto` call escalates `stuck`. A start blocked by a shortage is not
  counted.
- **Lapsed offers are stale at every cadence.** At cadence 1, 0.4.0 kept
  asking about them. Without archiving the worker stayed busy for good; with
  archiving, the host erred every turn (285 errors a year).
- **Hysteresis.** Breakdown, trust-floor and cohort rules re-arm only once
  the value is 10 back across the line. On the hands_on preset, a breakdown
  line at 70 had re-armed about 130 times a year.
- **Archiving folds personality receipts older than the window**, keeping any
  that an active response answers to. social_dynamics keeps 128 per crew
  member, so 21 to 27 years of replies filled them, and every later reply
  failed. The stuck guard found this in a century skip.
- **Tests:** 9 new (concerns, moot concerns, resume without an answer, auto-
  reply under both captains, the uncovered override, stuck, hysteresis,
  personality retention). The `morale` indicator was added to two test
  ships, whose crew could never answer before (the stuck guard showed it).
- **Lab (crew-lab):** `crew-sim --profile v2|v3` (v3 is the default with
  `--auto` or `--skip`) and `--concerns`. The gate claims on the game's
  scenario, both captains, a year at cadence 1 and 30: 0 host errors.
  Concerns under escalate: a median of 73 a year under consent and 57 under
  orders.

## 0.4.0

Cohorts for Stapledon's population (R2-CREW-POP CP-0, ledger D-73; about
1,000 aboard growing to about 1,500, D-75). Additive: a scenario without a
`cohorts` section behaves exactly as in 0.3.0, the six 0.2.0/0.3.0 parity
recordings replay byte-identically, and the snapshot gains `population`
only when cohorts exist.

- **New module `cohorts`.** A cohort holds counts, never individuals:
  people per mood band (content, uneasy, strained, breaking), per band of
  trust in the captain, and per year of age. Integer arithmetic only, so
  the VM and the interpreter agree bit for bit.
  - Moves between bands draw once per band, never per person: expected
    mode (default) rounds n·p; seeded mode draws per person below 13 and
    uses a normal approximation above. Cost does not grow with headcount.
  - Readouts: mean band, `division` (how split, 0..100) and `pressure`
    (strained and breaking, raised by low trust, 0..100).
  - Ship events are heard once by every cohort (major kinds by
    neuroticism; first contact also lifts open cohorts). Moods drift each
    week toward a target set by recent shocks, the voice's stress and
    shortages; trust drifts toward the voice's trust in the captain.
  - A yearly step: ageing, deaths by age band (fractions carried),
    births from adults aged 20-44 under the captain's `birth_policy`
    (encourage, hold, restrict), children joining departments at 18, and
    a department splitting off its ship-born once they are a quarter of
    it (16 groups at most). Births stop while a birth need is short.
  - **Birth policy is a source of tension** (Mark, 2026-10-13):
    restricting births costs trust and mood where many people are of
    child-bearing age, scaled by agreeableness and extraversion, for as
    long as the policy lasts; encouraging births while a birth need is
    short costs trust with the conscientious.
  - Default rates per mille of fertile adults a year: encourage 70, hold
    48, restrict 20, calibrated on the Stapledon founders pack. The first
    draft (60/30/8) was below replacement and the ship died out.
- **Session:** `birth_policy` and `depart` commands; cohorts catch up on
  every advance (365 ticks a year). `depart` (death, breakdown or left)
  promotes someone from the role's cohort: the role id stays (D-70 OQ2),
  the person is new (`<cohort>-p<n>`, named by the host, D-74), their work
  stops, traits come from the cohort mix plus a seeded offset. The trace
  carries a `promoted` record.
- **Auto-captain:** escalation rule kind `cohort` (indicator `pressure`
  or `division`, threshold 0..100), once per crossing per cohort.
- **Scenario:** optional top-level `cohorts` section (1-15 groups plus
  children), validated with the field named.

Measured (v0.54.8 strict VM, Apple silicon, lab founders pack: 1,000 aboard
in 10 departments plus children, five featured crew; 10-year skip at
cadence 30 with keep 30, seed 1):

| Run | Time |
|---|---|
| founders, no cohorts section | 19.6 s |
| founders, 1,000 people | 20.1-20.2 s |
| founders ×100, 100,000 people | 20.4 s |

Cohorts cost about 0.6 s a decade, the same at 1,000 or 100,000 people.
Pack claims (crew-lab, claims written before the runs; 18 of 18 hold over
seeds 1..3, split over 1..20): a calm year, the century (1,643 at year 100 under hold, the
top of D-75's band), births stop when the beds go dark, restricting births
escalates a cohort within ten years, a split cohort escalates and a
uniformly uneasy one does not. Two findings on the way: the restrict claim
first failed because the yearly grievance drifted away within weeks (fixed:
the grievance holds while the policy does), and decade skips without
archiving hit the 256-task cap (long claims run with keep 30, as the game
does). Observation for scenario design: ten years of restrict brought
births to zero in every run, because the grievance also sours moods.

## 0.3.0

For Stapledon's crew integration (R2-CREW CI-0; ailang-packages#137).
Existing commands, journal records and outcome codes are unchanged.
- 0.2.0 recordings replay byte-identically.
- The lab's consent and orders captains give byte-identical crew-sim output,
  checked to 80 turns.
- New features are opt-in.

- **`policy` command:** switch consent and orders mid-session, journalled
  (`Session.command`). The engine configuration keeps its founding policy,
  and the snapshot shows `command` once it differs.
- **`ship_event` command:** raise a ship event now. It joins the session's
  event list at the current tick and fires through the same path as a
  scheduled event, an advance to the current tick (see ailang#1812).
- **Archiving** (opt-in: start line `"keep": 1..10000`).
  - Folded away when older than keep: finished work and lapsed offers, with
    their agreements, reports, reliefs, evidence (including evidence caused by
    them), closed conversations and knowledge; and ship events, with their
    evidence and arguments (their ids are kept, so they never refire).
  - `completedCount` stays exact.
  - Only open conversation issues hold work.
  - The operation log keeps its newest 512 entries. Older operation ids
    leave the duplicate check, which matters only for hand-written
    recordings.
  - Without archiving, a busy session hits the 256-commitment cap near
    turn 290.
- **New module `auto`, the auto-captain.** It is opt-in: `session` does not
  import it.
  - `crew_standing_orders/1`: start agreed|always, rest tired|never, relief
    grant|deny|strained, a tired threshold, cadence 1..365.
  - `crew_escalation/1` rules:
    - refusal_under_orders;
    - breakdown and trust_floor, each once per crossing and re-armed on
      recovery;
    - major, read from the event list;
    - argument;
    - uncovered: an open conversation issue only the captain can answer.
  - `advanceAuto(session, AutoState, responses, orders, rules, n)` runs turns
    with the same host commands as a player and stops at the first
    escalation. From the second call on, `AutoState.calls` salts request ids,
    so a resume never reuses one.
  - At a cadence above 1, offers whose agreement fell due no longer occupy
    the worker.
  - `decideTurn` and `finishTurn` count escalations instead of stopping
    (lab).
- **Faster host identity check:** a structural comparison replaces three
  config encodings per host call.

Performance, measured on the crew lab's default ship, consent, no escalation
rules, archive 30, one seed:
- 500 turns take 28.5 s, linear.
- A 10-year skip (3,650 ticks) takes 1.8 s at yearly cadence, 16.8 s monthly,
  55 s weekly, and about 30 min daily.
- Each decision costs roughly 25 ms, much of it VM list-tail copying
  (ailang#1814).
- With escalation rules, a skip stops at the first escalation, so its length
  is not a fixed time.
- A cold compile peaks around 10 GB for `session` and 14 GB for `auto`
  (ailang#1812).

## 0.2.0

Crew strain (design `design_docs/planned/crew-strain.md`). Requires
`social_dynamics` 0.4.0.

- **Crew argue over lost capacity.** A ship event can take more than is
  available while running work holds the rest. The holders then take stances
  from their traits: hold score = (100 − A) + E/2 + C/2, plus 15 when
  overextended.
  - The least assertive are halted first (`social_dynamics` `halt`).
  - A halted crew member gains stress 5 + N/10.
  - One who held their ground loses regard for the colleagues who kept
    working. One who yielded gains +1 regard from them.
  - The argument is crew evidence `sf-<event>-<n>`.
  - Scenarios with events give crew a `regard` relationship (0..100, from 50).
- **Trust by personality.** New outcomes `complied_start` (a yes under
  orders) and `strained_start` (a yes while overextended). `traitDelta`
  scales every outcome's trust change by OCEAN traits and stress. Examples:
  - a strained yes: diplomat −1, engineer −2, skeptic −4;
  - an overridden refusal: −4 at A100 down to −12 at A0.
- **Strain in the response policy.** An optional `strain` block
  (`{indicator, threshold, shift}`) moves weight from accept and continue to
  decline and request_relief while the crew member is overextended, scaled by
  neuroticism. Policies without it are unchanged.
- The `sf-` id prefix is reserved for flows.
- **Behaviour change for orders runs.** Crew with OCEAN traits now get
  personal trust deltas, so orders sessions recorded on 0.1.0 replay to
  different trust values:
  - a "yes" under orders is `complied_start`, worth 2 − voice;
  - an overridden refusal costs −4 to −12, not a flat −8;
  - a denied relief costs −(2 + N/25), not −4.

  Consent sessions are unchanged. `session_test` pins the new values.

## 0.1.0

First release, split out of the local crew-lab example (S-CREW-CORE-SPLIT). A pure
captain/crew host for social and narrative games on `social_dynamics`:

- `scenario`: decode and validate `crew_scenario/1` JSON (captain and crew, OCEAN
  traits, priorities, starting indicators, offered work with held and spent
  supplies and bounded effects, rest, overextension, trust in the captain,
  supplies); `config(scenario, policy)`; `scenarioHash` (canonical sha256).
- `session`: the host. `start(scenario, line)`, `offer`, `ask`, `complete`,
  `startTask`, `resolve`, `cancel`, `captainReply`, `input` (NDJSON commands) and
  `recording`. Consent or orders, agreements, relief, conversations, gradual
  personality, atomic failures. `untraced(s)` skips per-call trace encoding for
  batch runs (same states, about 3x faster).
- `policy`: the authored response policy (`crew_response_policy/1`), reaction
  weights, `chooseReaction` and `authoredAnswer` (reaction plus answer body).
- `host_policy`, `actor_policy`, `personality_host`, `conversations`, `codec`.
- `example`: the five-specialist first-contact ship (generated from crew-lab's
  `data/watch-scenario.json`).

Long sessions: the answer bank keeps 64 answers for idempotent retries; when full,
answers to expired requests (which can never be retried) are dropped first, so a
session can run for many turns (60-turn crew-sim runs are clean). Scenario limits:
256 tasks, commitments and reliefs, 2048 evidence, 8192 knowledge. `callLimit` in
`crew_response_policy/1` is 0..64; the watch policy default is 12.

The public API is pure and deterministic. Known limits: the captain's id must be
`captain`; finished tasks are never archived, so runs slow down as they grow (one
seed: 12 turns about 1 s, 60 about 8 s, 120 about 40 s); conversation prompts are
still keyed by role in code.

Also in this first release:

- **Resource flows (S-CREW-BUBBLE-RESOURCES).** Optional fields in
  `crew_scenario/1`, so existing scenarios decode and replay unchanged:
  - resource `kind` (stock or capacity; a capacity is never consumed);
  - work `yields`;
  - top-level ship `events`, which move units at a tick and are heard by the
    whole crew.
- `scenario`: `Transfer`, `ShipEvent`, `Yield`, `resourceKind` and `yieldsOf`.
- `session`: applies due yields, then due events, after each completed advance.
- New module `flows`: balanced transfers (`transfer`, `transferAll`,
  `appliedDelta`, `balanced`). An outward transfer never takes reserved units.
  `social_dynamics` is unchanged; transfers use its existing
  `transferredIn` and `transferredOut` books.
