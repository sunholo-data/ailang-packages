# Changelog

## 0.7.0

Keyed upheaval stream and unrest thinning in module `history` (Stapledon's Voyage
ledger D-208, LL-5, OQ-S4, SD-14). Additive: every 0.6.0 export keeps its
signature and returns the same bits (`unchanged_probe_test` and `_smoke`
unchanged; `sunholo/celestial` remains 0.7.1).

Additions to module `history` (7 types, 23 pure functions, no RNG or I/O):

- **Record and types:** `UpheavalKind` (`Disaster | Revolution | Schism | Coup |
  Strike`), `Origin` (`BaseStream | UnrestStream | Injected`), `Upheaval = { t,
  kind, hPpm, origin }`, `Candidate = { t, kind, hPpm, keepPpm }`, `Draw`
  (`CountDraw | PositionDraw | KindDraw | KeepDraw`), `Endpoint` (`Start | End`),
  and `StreamError`. The package draws `Disaster` (`disasterHitPpm` = 300,000,
  D-198) and `Revolution` (`revolutionHitPpm` = 500,000, D-198) with a 50/50
  split (`revolutionShare` = 0.5, Design, OQ-U1); the caller injects `Schism`,
  `Coup` and `Strike` via `injected(t, kind, hPpm)`.
- **Constants:** `upheavalCellYr` = 128.0 yr, `upheavalCap` = 64, `upheavalGrid`
  = 1,048,576 (2^20 grid points per cell, 2^-13 yr ≈ 1.07 h step),
  `upheavalDomainYr` = 2^40 = 1,099,511,627,776.0 yr, `maxUpheavalSpanYr` =
  2^19 = 524,288.0 yr (at most 4,097 cells per call), `maxUpheavalRatePerYr` =
  0.03125 (1/32 yr^-1), `referenceUpheavalRatePerYr` = 0.005 (1/200 yr^-1, Earth
  Design rate, OQ-S4), `unrestFactor` = 3 (SD-14), `unrestScale` = 1,000,000 ppm,
  `revolutionShare` = 0.5 (Design), `disasterHitPpm` = 300,000,
  `revolutionHitPpm` = 500,000.
- **Cap and tail probabilities:** Each 128-year cell draws a Poisson count capped
  at K = 64 (`λ = (f × rate) × 128.0`). Tail probabilities `P(N >= 65)` across
  the four regimes:
  - Earth base (1/200 yr, λ = 0.64): `1.6 × 10^-104`
  - Earth candidates (3/200 yr, λ = 1.92): `4.8 × 10^-74`
  - Base at cap rate (1/32 yr, λ = 4): `3.2 × 10^-54`
  - Candidates at cap rate (3/32 yr, λ = 12): `1.3 × 10^-26`
- **Source contract:** Callers pass a pure uniform source `u: (int) -> float`
  returning values in `[0, 1)` for every integer index, negative cells included.
  Fixed per-cell indices: `256c` count, `256c + k` position (`k = 1..64`),
  `256c + 64 + k` kind, `256c + 128 + k` keep (candidates only), and
  `256c + 193 .. 256c + 255` reserved and never read. Event times
  `t = (c × 2^20 + q) / 2^13` are exact float64 grid points in `[128c, 128(c+1))`
  for every cell `-2^33 <= c <= 2^33 - 1`.
- **Streams, clipping and thinning:** `upheavalStream(u, ratePerYr, t0, t1)`
  produces the base stream; `mindSpan(h)` and `upheavalsIn(h, u, ratePerYr, t0,
  t1)` clip to a history's technological span `[techT, endT)` (Design, OQ-U3)
  after validating the caller's window. `unrestCandidates(u, ratePerYr, t0, t1)`
  draws candidates at `3 × rate` with `keepPpm = min(floor(u_keep × 10^6),
  999,999)`; `keeps(c, unrestPpm)` retains iff `keepPpm < U` for `U` in
  `[0, 10^6]` (`U = 0` preserves the base stream bit-for-bit; `U = 10^6` keeps
  all candidates for 4× total rate); `keptUpheaval(c)` converts to `UnrestStream`;
  `upheavalsWithUnrest(u, uUnrest, ratePerYr, unrestAt, t0, t1)` merges base and
  kept candidates (`BaseStream` before `UnrestStream` on equal `t`).
  `mergeUpheavals`, `mergeStreams` and `appendStreams` combine lists and results
  (stable left-first on ties; first `Err` left-before-right).
- **Errors (`StreamError`):** Every stream producer returns
  `Result[_, StreamError]` with six causes: `InvalidUniform(cell, index, draw)`,
  `NonFiniteEndpoint(Start | End)`, `ReversedWindow(t0, t1)`, `BadRate`,
  `OversizedWindow(span)` and `BadUnrest(t, unrestPpm)`. `Ok([])` means no event
  in a valid window (or a barren history / empty clipped intersection) and never
  masks a fault; consumers must propagate `Err`.
- **Long-span split:** Any clamped span above `maxUpheavalSpanYr()` (524,288 yr)
  returns `Err(OversizedWindow(span))` rather than truncating. Longer spans are
  evaluated as consecutive half-open windows `[t0, t0 + 2^19)`,
  `[t0 + 2^19, t0 + 2^20)`, ... joined with `appendStreams`, exact under the
  half-open window concatenation law.

## 0.6.0

A star's age gates the stages of life on its worlds (Stapledon's Voyage ledger
D-193: "star age is a big factor"). Additive: every 0.5.0 export returns the
same bits (`baseline` gains `standardNormalQuantile`, the same Acklam
approximation `quantileOf` already used). A world at Earth's age or older keeps
every 0.5.0 number exactly.

New module `age`:

- `msLifetimeYr(mSun)`: main-sequence lifetime from stellar models, Rushby,
  Claire, Osborn & Watson 2013 (Astrobiology 13, 833) Table 3, log-log between
  its knots (0.2 to 1.2 suns; 10.9 Gyr for the Sun), the end segment's power law
  beyond them (Design above 1.2 suns). The textbook 10 Gyr M^-2.5 (Waltham 2017
  eq. 14, "order-of-magnitude") is 27 % short at 0.8 suns.
- `habitableYr(age, mSun)`: years of a habitable surface, min(age, tMS) less
  `settleYr()` 0.163 Gyr (the Sun's 4,567.3 Myr, Connelly et al. 2012, less
  Earth's oldest liquid water, 4,404 Myr, Wilde et al. 2001).
- The gates, read against Earth's 4.404 Gyr (`earthHabitableYr`):
  - life: Sandberg, Drexler & Ord 2018's rate model with its own time scaled,
    1 - (1 - fLife)^(h/hE) (`lifeAt`); fast abiogenesis is plausible (Kipping
    2020: a rapid rate is at least 2.8 times more likely);
  - complex life and minds: the hard-steps law (Carter 1983; Watson 2008,
    best guess n = 4; Snyder-Beattie et al. 2021, four transitions), cumulative
    ((h - d)/(hE - d))^n after the oxygenation delay d = 1.974 Gyr (Earth's water
    to the Great Oxidation's onset, 2.43 Ga: Gumsley et al. 2017; Bekker et al.
    2004), n = 2 to complex life and 3 to minds (`complexGate`, `mindsGate`).
    Complex life needs oxygen (Catling et al. 2005: oxygenation "could preclude
    complex life on Earth-like planets orbiting short-lived stars").
  - Capped at Earth's time: an older world is not credited with more (Design,
    between the hard-steps law and Mills et al. 2025's "no hard steps").
- `paramsAt(p, h)`: a world's own parameters; times and fTech unchanged, so
  `history`, `epoch_statistics` and `propagate` take it as they are.
- `AgeEstimate` (`AgeNormal(mean, below, above)`, `AgeRange(lo, hi)`,
  `AgeUnknown`: the thin disc's ages, uniform over 10 Gyr), `ageNodes`,
  `habitableNodes`, `paramsOver(p, nodes)` and `paramsKnowing(p, estimate, mSun)`:
  a world whose age is uncertain as one parameter set whose epoch-0 shares are
  exactly the mixture's (`stateShares` is linear in fLife, fLife fComplex and
  fLife fMinds). `ageFactors(fLife, nodes)` and `paramsWith(p, factors)` are the
  same split in two: the factors depend on fLife alone, so a caller holding
  1,080 universes computes them once per life node. `ageQuantileYr(estimate,
  mSun, u)` draws a hidden true age.
- `propagate.complexEmergenceRate(p)`: the Complex -> PreTech hazard
  `mixtureGroups` already used, exported for callers that prepare groups.
- `lineageShare(fLife, nodes)`, `discLineageShare(fLife)`: the share of a
  technological lineage's chance a population's ages leave, for a selection
  setting's count. Over the thin disc: 0.597 (fLife to 0) to 0.604 (fLife 1).

Check values (`age_test`, 14 tests): the Sun keeps every baseline fraction bit
for bit; a 0.3 Gyr star has no complex life and no minds, and life at 3.1 %
(fLife 0.632 at baseline); an F star of 1.6 suns near the end of its 2.6 Gyr
main sequence has complex life at 3.6 % and minds at 0.7 % of the baseline's,
and none before 2.1 Gyr; a 2-sun star never; nesting holds; life is the rate
model with the time scaled; the mixture's shares equal `stateShares` of
`paramsOver` to 1e-12; a young star turns the sampler's complex world microbial
with the same uniforms; the factors reproduce `paramsOver`; the exported rate
is `mixtureGroups`' for one universe.

## 0.5.0

A mixture's prediction, prepared once and cheap for every world. Additive;
0.4.0 outputs unchanged (`priorNodes` returns the same 1,080 nodes byte for
byte, now three times faster: the minds-tech-lifetime draws are made once and
shared by every life node, and the node list is no longer built by repeated
appends).

`propagate` gains `MixtureGroup`, `mixtureGroups(parts)` and
`propagateGroups(groups, evidence, years)`. The parts of a mixture that share
their times (lifetime, window, trace persistence) share every kernel row but
the one from Complex, which is affine in the emergence rate; so they collapse
to their summed belief mass and the Complex-weighted mean rate. Reweighting
every part by a per-state likelihood (Bayes inside each universe) multiplies
each group's mass by it, state by state, so one prepared set of groups (six for
the default grid) predicts any world from its evidence. Tested equal to
`propagateMixture` over all 1,080 default universes to 1e-12 per state, with
and without evidence, at 0, 37, 512.5 and 2e5 years. A world's prediction
costs six row sets instead of 1,080 propagations.

## 0.4.0

The literature's uncertainty as a set of universes, learning from what is seen,
and prediction across many universes at once. Additive: every 0.3.1 export
returns the same bits (baseline's life quantile now calls the newly exported
`lifeOfDex` with the same operations; `unchanged_probe_test` and every 0.3.1
test pass unchanged). For a ship (or any reasoner) that must not know which
universe it is in: its chances start from the priors, not from one draw.

New module `ensemble`:

- `priorNodes(baseline, grid)`: the four dialled priors (the abiogenesis rate
  model for life; log-uniform minds, tech, lifetime) as a fixed, weighted set
  of universes, the same for every caller and seed. Minds, tech and lifetime are
  Gauss-Legendre in the prior quantile (minds split at the kink where complex
  life saturates); life is Gauss-Legendre in log10(lambda V t) on panels
  weighted by the Normal density, with one node per tail at the tail's median
  quantile. Every node is a `selection.drawParams` draw with the node's fLife.
  `defaultGrid()` is 1,080 universes; `finerGrid` halves every life panel and
  doubles every count. `gaussLegendre(n)` (Newton on P_n, checked against the
  published 16-point table to 1e-15) and `normalMass` are exported.
- `reweigh(nodes, logLik)`: Bayes over the universes, scaled so thousands of
  observations cannot underflow; `-inf` (impossible) removes a node.
  `BadLikelihood`, `NoWeightLeft`.
- `meanOver`, `mixVectors`: expectations and the predictive law over nodes.

`epoch_statistics.stateShares(params)`: the eight states' shares at epoch 0
(the prior a ship holds about a world it knows nothing about, in one universe).
It is the formula the Stapledon game carried as `evidence.priorOf`, moved here
so the package is its one copy.

`propagate.propagateEach(parts, years)` is `propagateExact` on every
(belief, params) part, bit for bit (tested on all 1,080 default universes at
0, 37, 512.5 and 2e5 years), computing the rows that depend only on the times
once per distinct lifetime; `propagateMixture(parts, years)` is their weighted
mean: the prediction of a belief held across many universes.

Measured (default grid, 1,080 universes; finer grid, 29,376):

| Quantity | default | finer | closed form |
|---|---|---|---|
| E[fLife] | 0.50196 | 0.50200 | 0.5020 |
| E[fMinds] | 0.14458 | 0.14462 | 0.1446 |
| E[fTech] | 0.21442 | 0.21498 | 0.2150 |
| E[lifetime] yr | 7.2362e6 | 7.2382e6 | 7.238e6 |
| predictive sterile | 0.49790 | 0.49800 | |
| predictive microbial | 0.26296 | 0.26272 | |
| predictive complex | 0.23717 | 0.23731 | |
| predictive technological | 2.2526e-5 (1 in 44,393) | 2.2594e-5 (1 in 44,260) | |
| P(no technological world now among 4e10 habitable-zone worlds) | 0.4900 | 0.4888 | |

The last row is this baseline's version of Sandberg, Drexler & Ord's headline
(arXiv:1806.02404, s3.2: P(N < 1) = 52 % in the Milky Way with lifetimes to
1e10 yr and uncertain astrophysics; this baseline caps lifetime at 1e8 and fixes
the astrophysics). Learning, as tested: one world found living lifts the
chance of life at the next from 0.50 to 0.993; twenty found sterile drop it to
3e-4; one found technological lifts the chance of minds at another from
2.25e-5 to 2.3e-3, with the mean lifetime from 7.2e6 to 4.9e7 years.

## 0.3.1

Fix: builds on AILANG 1.0. Published 0.3.0 imported `nth_or` and `abs_Float`, pre-1.0
aliases that AILANG v0.64.0 removed, so it failed to load on v0.64+ and 1.0 (IMP010).
It now uses `nthOr` and `absFloat`, depends on `sunholo/celestial` 0.7.1 (the
1.0-ready release), and raises the `ailang` floor from `>=0.56.1` to `>=0.64.0`.
Consumers on older AILANG resolve 0.3.0 as before. No API change.

## 0.3.0 — 2026-11-12

Universe selection, and the closed forms a calibration needs. Additive: every
0.2.0 export returns the same bytes for the same inputs (a 311,423-byte probe
of all of them is identical before and after, on the VM and the interpreter).
Built on 0.2.1: it keeps that release's `sunholo/celestial` 0.7.0 dependency.
Not published from this branch.

New module `selection`:

- `drawParams(baseline, [u1,u2,u3,u4])` is one **draw**: the prior quantile of
  life, minds, tech and lifetime at the four uniforms, bit for bit, with
  complex life following minds as `applyDial` moves it. Nothing is selected.
- `dialOf(baseline, params)` writes a parameter set as an `applyDial` dial and
  checks the round trip to 1e-12. It refuses (`NotADial`) what no dial in
  `applyDial`'s [-100, 100] dex domain can give. **2.25 % of draws are in that
  class**: a life fraction more than 100 dex below its median (the life prior
  is that wide). Such a draw is still a valid `Params` for `historyOf`.
- `priorMeans`, `luckOverMedianDex`, `luckOverMeanDex`, `luckProbability`: the
  three statements of luck. The prior means are 0.5020 (life), 0.1446 (minds),
  0.2150 (tech) and 7.238e6 yr (lifetime); their product is 1.130e5, 2.752 dex
  above the product of the medians (199.9).
- `statisticsOf(setting, params)` and `accepts`: the acceptance test's three
  expected counts (found, ended, late) and whether each is inside its band,
  edges included.
- `acceptanceProbability(baseline, setting, grid)`: the prior probability that
  a draw is accepted, by the closed-form distribution of a sum of two uniforms
  inside Gauss-Legendre panels over the life factor and the lifetime, the panel
  ends placed on the kinks. `productTail(baseline, threshold, grid)` is the
  same for a threshold on the product, through a sum of three uniforms. Both
  return `{p, error}`, `error` being the change when the grid is doubled, and
  refuse (`NotConverged`) a change above 1e-6 of `p`. `expectedDraws` is 1/p.
- `sumUniformCdf`, `sumUniformSurvival`: a sum of one, two or three uniforms of
  given widths, with full relative accuracy in both tails.
- Every function returns a `Result`; nothing returns a default in place of an
  answer. `SelectionError` names the thirteen reasons.
- The ended-sign time is held to the window: `endedYr` above W/2 − L
  (`statisticsOf`, `accepts`) or above W/2 − the longest prior lifetime
  (`acceptanceProbability`) is `Err(EndedOutsideWindow)`. Without the bound the
  count had no ceiling (found in review: 1e12 years gave 1,000 ended worlds
  where 5 can exist).
- Reach shares must lie in (0, 1]; AGENT.md says how to write "no reach below
  some lifetime".

Values computed here, with the change on doubling the grid (all run, none
tuned):

| Quantity | Value | Change on doubling |
|---|---|---|
| P(fLife·fMinds·fTech·L ≥ 3.2e7), the calibrated universe (proposed LW-55p) | 2.79607e-4, **1 in 3,576** | 0 (below rounding) |
| the same at 10^7.5 | 2.88440e-4, 1 in 3,467 | 0 |
| Calibrated universe over the product of medians | 5.204 dex | — |
| Calibrated universe over the prior mean | 2.452 dex | — |
| P(product ≥ the median product) | 0.27392 | 0 |
| P(product ≥ the prior mean product) | 0.05787 | 0 |

The review's estimate for LW-55p was "about 2.9e-4, 1 in 3,500"; the computed
value is 2.796e-4.

`epoch_statistics` gains, each returning `Result[_, EpochError]`:

- `endedShares(params)` and `endedWorlds(params, hzWorlds)`: Remnant, Ecocide
  and Transcended at epoch 0 for the one-lineage history model.
- `lateShare(gapYr, lifetimeYr)`: min(1, G/L).
- `lineageShares(params, lineagesPerWorld)`: alive and remnant shares for
  evenly spaced lineages on one world, in closed form. It is not a generator
  and not `history`'s model.
- **A correction to a printed table.** seti-factors §3.4 prints 15 % and 80 %
  for the share of living contacts that end within 16,000 years at lifetimes of
  1e5 and 1e4 years. Those are 1 − exp(−G/L), a memoryless lifetime. With the
  fixed lifetime this model has they are 16 % and 100 %. Every other cell of
  the four rows is reproduced at its printed figure.

`baseline` exports `abiogenesisSigmaDex()` (50, the width of the life prior's
log-rate); `lifeQuantile` reads it, with no change in any quantile.

Evidence: `selection_reference_test.ail` holds `acceptanceProbability` and
`productTail` to an independent Python oracle (`tools/selection_oracle.py`:
clipped areas inside adaptive Gauss-Kronrod, and a 1e7-draw Monte Carlo of the
priors) at 12 regions with p from 0.98 down to 2.2e-6, to 1e-8 of the value
and within 3 Monte Carlo standard errors; the largest measured gap is 1e-11.
`tools/selection_mutants.sh` applies 31 deliberate faults; every one fails a
test. `tools/selection_validation.md` has the tables and commands.

## 0.2.1 — 2026-11-12

Update the exact `sunholo/celestial` dependency from 0.6.0 to 0.7.0 so callers
can combine worlds' propagation API with celestial's additive ICRS TAN image
projection. All worlds AILANG source, tests, public APIs, effect ceilings and
numerical results remain those of published 0.2.0. Its only imported celestial
module, `ism`, is byte-identical across these dependency versions.

## 0.2.0 — 2026-11-12

New module `propagate`: the prediction at arrival. It moves a belief over the
eight planet states forward by an interval in years. Additive; no existing
output changes.

- Every propagator returns `Result[Belief, PredictionError]`. A prediction
  that was not computed is an `Err` naming why (`InvalidParams`,
  `InvalidBelief`, `InvalidRates`, `InvalidYears`, `OutsideExactDomain`,
  `SeenImpossible`); the input belief is never returned in its place.
- `transitionRates(params)` is a continuous-time Markov generator derived from
  the parameters `history` draws from: exits at 1/(mean sojourn) (`1/E[lead]`,
  `1/L` split 0.75/0.15/0.10, `1/E[traces]`) and the sampler's exact epoch-0
  hazard for Complex -> PreTech. It is defined for every parameter set
  `history` accepts (`validParams`).
- `propagate(belief, rates, years)` solves any such chain by uniformisation
  with scaling and squaring: non-negative, sums to 1, the identity at 0 years,
  composable within 1e-12. Two- and three-state chains match their analytic
  solutions to 1e-12; the baseline generator matches a 50-digit Python oracle
  to 6e-16.
- `historyKernel(params, seen, years)` and `propagateExact(belief, params,
  years)` are the sampler's own conditional law, in closed form (one
  Gauss-Legendre piece), for a world known only by its label. They are exact
  inside `exactDomain(params, years)` (`windowYr >= 2e5`, `years <=
  windowYr/2 - 1e5`) and refuse outside it. They must be called once with the
  whole interval, never chained. An independent oracle's reference table
  (`propagate_reference_test.ail`, 42 cells, generated by
  `tools/propagate_reference.py`) holds them to 1e-9; seeded histories drawn
  by `historyOf` agree within 4 standard errors at eight (state, interval)
  pairs.
- **The chain is an approximation of the sampler, and not a close one at long
  intervals.** Largest measured gap in one probability at baseline: 0.523,
  seen PreTech, 1e5 years on. Seen Technological it is 0.368 at L years on (a
  technological epoch lasts exactly `L`, so the sampler has none left; a
  memoryless chain keeps exp(-1)), 0.011 at 10 % of `L` and below 5e-5 up to
  1 % of `L`. `tools/propagate_validation.md` has the tables. Nothing was
  tuned to close the gap.
- `history` now exports its fixed constants (`preTechLeadLoYr`,
  `preTechLeadHiYr`, `collapseShare`, `ecocideShare`, `transcendenceShare`).
  Sampler outputs are unchanged.

## 0.1.0 — 2026-11-02

Initial pure life-and-worlds package: cited baseline-2026.11 with Sandberg's
abiogenesis-rate prior, explicit dex offsets and saturated effective luck,
a cancellation-safe exponential-disc count/CDF model, piecewise SAG13 planet
occurrence in the published units, and immutable histories from keyed uniforms
provided by callers. Joint pathway thresholds keep lineages nested across
richer dials with identical technological onsets. Includes scientific source
qualifications and three corrected historical reference-table cells.


Synthesis helpers (`planet_model`, still in initial 0.1.0): selected 18-knot
Pecaut-Mamajek2022.04.16 dwarf mass sequence; the central connected
Chen-Kipping 2017 median-coefficient radius curve; an explicitly adopted 128-cell
log-mass prior and linear-radius Gaussian conditional mass approximation.
This is not Forecaster's posterior or Mann 2019's K-band mass relation, and is
for labelled synthetic values only. Independent source-node/70-digit numeric
checks, finite/endpoints/quantile-order grids and a Python conditional-CDF oracle
cover the helper, with strict-VM/interpreter byte parity.

`epoch_statistics` keeps the reusable finite-window expectations with the
history model: exact clipped technology/trace probabilities and a capped
log-uniform persistence mean, including equal/narrow-bound cases. The game's
census now composes these probabilities rather than owning scientific maths.
Existing sampler outputs and broad-prior float64 expectations are unchanged.
