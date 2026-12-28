# AGENT.md: sunholo/observe

## When to use

Use this package when something far away is seen or heard by light: when the
light arrives (`lightcone`), whether there is enough of it to measure
(`photon`, `link`, `wasteheat`), and what a set of measurements says about a
world (`belief`).

**Timing (`lightcone`, c = 1, light-years and years):**
- When the light now arriving left a static source: `seenAt(t, obs, src)`
  = t − |obs − src| (the newest news from home, its age).
- When a signal sent after a ship left catches it on a straight outbound
  cruise: `catchUp(delta, oneMinusBeta)` = delta / (1 − β).
- How much history from home a moving ship receives per second of its own:
  `earthRate(pos, heading, phi)`, the Doppler factor γ(1 + β cos θ) for home's
  direction. Below 1 receding (e^−φ straight away), above 1 approaching.
- Relaying a plan via home: a plan sent from port a reaches home |a| later,
  and home's reply reaches port b |b| after that. `linkWindow(a, b, legT,
  covered)` is the wait at b after arriving, max(0, |a| + |b| − legT);
  `triangleExcess(a, b)` is the pure geometry |a| + |b| − |ab|.
- Whether a point is on the ray of a beam home aims at a port:
  `onBeamLine(port, p, angTol)`.

**Budgets (`photon`, `link`, `wasteheat`, SI units):** an instrument's reach is
the output of a budget for stated inputs, never an authored range.
- Photons from a star into a telescope: `photonRate(src, distanceM, apertureM,
  band, throughput)`; a star is a `Blackbody`, a band is a top-hat `Band`
  (`bandOf`, `resolutionElement`).
- How faint a planet is beside its star: `planetContrast(geomAlbedo,
  planetRadiusM, orbitM, phaseRad)`.
- How long a spectrum takes: `planetBudget(...)` gives the signal, background
  (residual starlight + local zodi + exozodi) and dark rates; then
  `snr(S, B, D, seconds)` and `timeToSnrS(target, S, B, D)`. The thresholds
  are `constants.snrHint()` (5) and `snrStrong()` (10).
- Whether the planet can be separated from its star at all: `observable(...)`,
  `iwaLimitDistanceM(...)`; and the noise floor, `noiseFloorContrast`.
- How far a transmitter is heard: `linkSnr(eirpW, distanceM, areaM2,
  bandwidthHz, tSysK)`, `integratedSnr`, and the inversion `reachM(eirpW,
  targetSnr, areaM2, tSysK, nPol, bandwidthHz, seconds)`.
- How much a civilisation's waste heat brightens its star in the infrared:
  `wasteHeatExcess(gamma, lambdaM, starTempK, wasteTempK)`.

**How long and how often a beam is on you (`ladder`, SI, OB-119..OB-150):**
the link budget says how far a transmitter is heard while its beam is on the
receiver; `ladder` says for how long and how often. `beamFraction(powerW,
eirpW)`, `dwellTrackedS(beamRad, speedAcrossMs, targetDistanceM)`,
`longestTrackS`, `onSignalS(etaTx, dwellS, trackS)`, `litShare(fTx, fBeam,
fSky)`, `expectedCrossings(p, onS, lookS)`, `codedReachM`, `beaconRevisitS`.
The registry's reference radar: `typicalRadarOnS()` (217.6 s) and
`areciboRandomLitShare()`. **Integrate a radar for at most `onSignalS`, never
for the whole look**: a long stare gains crossings in proportion to its length,
not reach.

**A beacon's target list (`beacon`, SI, OB-188..OB-196):** a beacon visits a
list of stars in turn (Benford et al. 2010, Eq. 6). `targetsInSweep(beamRad,
sweptShare)` = 16F/θ² targets; `listRevisitS(targets, dwellS)`;
`spotDiameterM(beamRad, distanceM)` and `insideBeam(offAxisM, beamRad,
distanceM)` (a ship at a targeted star is inside; one 550 AU off the axis may
not be); `expectedVisits(lookS, revisitS)` and `hearChance(lookS, revisitS,
perVisitDetect)`. The registry's beacon is `designBeacon...` (1e17 W, 1 s, a
1e-4 rad beam over 1e-4 of its sky: 160,000 targets every 1.852 days). The
paper's beacons are broadband pulses (`broadbandPulseHz`, wider than 1 MHz):
heard by `ladder.codedReachM`, 376 ly to the hint, not the narrowband 11,900.

**A star as a gravitational lens (`lens`, SI, OB-168..OB-187):**
`focalDistanceAu(radiusSun, massSun)` (the Sun 547.8 AU) is R / the weak
deflection from `sunholo/relativity`; `onAxisGain(gm, lambdaM)` = 4π² r_g/λ;
`averagedGain(gm, lambdaM, zM, apertureM)` is what a telescope actually
collects from a point source (far less than the on-axis gain once the aperture
is wider than `psfCoreRadiusM`); `lensedLookSnr(distanceM, apertureM, seconds,
fluxRelEarthTwin, gainRelSun)` for a whole-planet spectrum. **At radio
frequencies the Sun's corona moves the focus out** (`solarPlasmaCriticalHz`,
`solarPlasmaFocusM`, `solarPlasmaNearestFocusM`): no focus at all below about
120 GHz at the limb, and at the hydrogen line none nearer than 0.6 ly. Do not
apply `onAxisGain` to radio at the vacuum focal distance.

**A black hole as a lens, and a fall onto it (`lens`, from 0.4.1, r_s units):**
a dark lens has no surface and no corona, so its focal line starts close in.
`darkLensFocusImpactRs(zRs)` is the impact parameter (r_s) of the rays that
cross the axis zRs behind the hole, from `sunholo/relativity`'s exact
deflection (weak field sqrt(2z)); `darkLensGainAt(massSun, zRs, lambdaM)` is
the on-axis gain there by stationary phase: `onAxisGain` far out, 1.1 % more at
2190 r_s for 10 M☉. Needs zRs >= 100 (paraxial). `freeFallProperTimeS(massSun,
fromRs, toRs)` is the faller's proper time from rest (the exact cycloid, equal
to the Newtonian fall time); `freeFallStartRs(massSun, seconds, toRs)` inverts
it (10 M☉, 90 days to 2190 r_s: 1.3618e7 r_s, 2.688 AU);
`freeFallBetaAt(fromRs, atRs)` is the speed a static observer at atRs measures
(0.02137 there).

**A mass passing a star (`encounter`, from 0.4.1, SI):** `tidalKickMs(gm,
passM, speedMs, orbitM)` = 2GMa/(q²V), the largest kick (relative to the star)
a planet at a gets from a mass passing at q and V, in the impulse
approximation and the distant tide (a << q); `earthKickFraction(massSun,
passAu, speedKmS)` is Earth's kick over its 29.78 km/s (10 M☉ at 10 AU and
45 km/s: 13 %). **Invalid when the passage time q/V is not short against the
orbital period** (10 AU at 45 km/s already lasts about a year): slower or wider
passes kick far less, and within a few AU the outcome is chaotic.

**The corona as the noise; the dark lens's photons (`lens`, from 0.5.0, SI,
OB-197..OB-201):** `lensedLookSnr` is the 2018 point-source photon figure
(10³ in 1 s) and **ignores the Sun's corona**. Turyshev & Toth 2020 treat the
planet as the extended source it is and find the corona dominates the noise:
`coronaLimitedSnrPerRootS(zM, apertureM, distanceM, radiusRelEarth,
brightnessRelEarth)` is their Eq. 126 (1.24 per root second for 1 m, 650 AU,
30 pc; 800 times below the 2018 figure). It is linear in the planet's radius
and surface brightness (not its area) and inverse in its distance (not the
square). `starCoronaSnrPerRootS` assumes another star's corona is the Sun's in
the star's own units (an assumption). A black hole has no corona:
`darkLensSnrPerRootS` is the planet's own shot noise, from
`darkLensPhotonRate`, the smaller of the extended blur (`blurPhotonRate`) and
the point-source rate (`pointPhotonRate`, once the image, `imageRadiusM`, fits
inside the aperture).

**Technosignatures (`techno`, from 0.5.0, OB-202..OB-206):** Lin et al. 2014's
gases, CF4 (half-life 50,000 years: a remnant keeps it hundreds of thousands
of years) and CFC-11 (short-lived: an active civilisation). `cf4Ppt(tau, dt)`
is Lin's constant production (40 ppt in 1950, 75 today) with decay;
`cf4LastsYr`; `linDays(gas, pal)` their Fig. 2 (10 PAL from the text, 1 and
100 read from the figure); `timeRelO2(gas, pal, hostTeffK)` the gas's time over
the O2 time in the same light. Loeb & Turner 2012's night lights:
`earthNightContrast` (1 / 6e5), `lightsContrast`. The reading:
`readTimeS(threshold, depth, snrPerRootS)` = (threshold / (depth × rate))²,
`continuumReadS`, `gasReadS`, `lightsReadS`, `featureSnr`. **A game
approximation:** Lin's times are transmission against a white dwarf; the
transfer to a lensed reflected-light spectrum keeps each gas's strength
relative to O2 and ignores the planet's thermal emission (which would shorten
the gas reading).

**From 0.6.0, `survey` also prices hovering and circling a lens (`hoverAccelMs2`, `hoverDvPerDayMs`,
`circularSpeedMs`, `orbitPeriodS`, `planeChangeDvMs`), hops at a chosen speed (`hopMassKg`, `hopTimeS`),
long tours (`nnTourLengthEstimate`, an estimate) and blind pointing (`orbitImageRadiusM`, `offImageDwellS`).**

**Touring a focal sphere; holding a focal point (`survey`, from 0.5.0,
OB-207..OB-209):** `focalPoint(lens, toWorld, F)` is the antipode;
`angleBetween`; the ship flies the chord, `chordLength(r, theta)`, not the arc;
`nearestNeighbourOrder(ds, start)` and `tourOrder(ds)` (repeated nearest
neighbour: **a heuristic**, not the shortest order); `tourLength(r, ds,
order)` = out + chords + back. Station keeping: `sunReflexSpeedMs` (12.46 m/s
from Jupiter), `sunReflexAccelMs2`, `focalDriftMs(v, z, z0)` = v z / z0,
`imageOrbitAccelMs2`, `holdDvPerDayMs` (0.072 m/s a day for an Earth twin at
30 pc and 650 AU), `photonDriveMassKg(m, dv)` = m dv / c.

**What a narrowband radio detection is worth (`seti`):** nothing natural is
narrower than about 1e-6 of its frequency (Tarter 2001), so a false narrowband
signal is noise or interference. `thermalFalseAlarm(snr, searchTrials(...))`,
`falseAlarm(snr, trials, soiRatePerLook())` (1 in 2,769 target observations,
Breakthrough Listen), `referenceWindowFraction()` (a re-observation within
+-2 kHz of 800 MHz), `narrowbandLogLr(looks, ...)` and `referenceLogLr(looks,
threshold)`. A first detection at SNR 10 is worth a likelihood ratio of 2,769;
a confirmation in its window, 1.5e12; a hint (SNR 5) nothing. `belief` weighs a
miss against `searchThresholdSnr()`, S/N 10 (Price et al. 2020): a re-look that
would have reached SNR 10 only halves a candidate, one that would have reached
20 rules it out (OB-165, OB-167).

**Belief (`belief`, a game model):** `posterior(prior, host, observations)` is
Bayes over the eight planet states. `likelihood(signal, host, state)` is the
chance a world in that state shows a signal. Every number in this module is a
design value awaiting review; none comes from the physics registry.

**A long-lived gas fades after its makers end (`belief`, 0.8.0, OB-215..OB-217).**
`likelihoodRow`'s IndustrialGas row gives Remnant, Transcended and Ecocide one
chance however long ago they ended. CF4 is readable (>= 1 PAL) for
`industrialGasLastsYr(L)` = `techno.cf4LastsYr(L, 1)` years after L years of
industry (40,498 for a century, 515,276 at the steady state), then not at all.
`industrialGasAt(host, state, L, t)` is the chance at a known time t since the
end. When t is unknown, build a `GasFade` from the prior on it: `gasFadeOf(GasEpoch)`
does that under sunholo/worlds' epoch model (t uniform on [0, W/2 - L], a
collapse's traces log-uniform), and then use `likelihoodRowFaded`,
`likelihoodFaded`, `posteriorFaded` or `evidenceFaded` (the eight states'
likelihoods to a factor common to every state and fade, so vectors from
different universes' fades can be mixed). `noGasFade()` is 0.7.0's row, bit for
bit. Weighing many absences of the gas with the constant row rules out
universes with many ended civilisations far too hard.

**Transient strike flash and host contrast (`flash`, 0.9.0, OB-233..OB-235):**
a transient's total flux placed on the Sun's apparent V-magnitude scale
(`1,361 W/m^2` at `m = -26.74`, as if the flash had the Sun's spectrum; not a
true bolometric magnitude),
needing no bandpass or detector budget.
- `apparentMagnitude(e, fRad, tau, dLy)` computes
  `F = e fRad / [4 pi (dLy ly)^2 tau]` (W/m^2) and returns raw
  `-26.74 - 2.5 log10(F / 1361)` (`e` in J, `fRad in [1e-12, 1]`, `tau` in s,
  `dLy` in ly; positive dimensional inputs in `[1e-12, 1e40]`, no log of zero).
  At `fRad = 0.30, tau = 100 s, dLy = 10 ly`: `4.374e23 J` gives `15.927 mag`
  (OB-233: `15.9 mag`); `6.346e19 J` / `15 Gt` gives `25.5 mag` (OB-235). Ten
  times the distance adds exactly `+5 mag`.
- `fluxOverHost(e, fRad, tau, hostLumW)` = `(e fRad / tau) / hostLumW` and
  `fluxOverSun(e, fRad, tau)` (using `solarLuminosityW()` = `3.828e26 W`) return
  the exact distance-independent physical flux ratio over the host star
  (OB-234: `3.428e-6`). Do not compute contrast from tenths-rounded display
  magnitudes (`10^(-13.6/2.5) = 3.63e-6`), which introduces rounding drift.

It is pure: no effects, deterministic, and the same bits on the bytecode VM
(`--strict-bytecode`) and the interpreter.

Do NOT use it for:
- Moving sources. `seenAt` is exact only for sources static in the frame. For
  Solar System bodies use `sunholo/celestial`'s `lighttime` (a retarded-time
  iteration).
- Aberration, the Doppler factor of an arbitrary direction, or 1 − β itself:
  use `sunholo/relativity` (`optics`, `kinematics`).
- Accelerating legs in `catchUp`: it assumes the whole outbound path is a
  straight cruise at one β from departure.
- Real stellar spectra, real filters, or mission planning. The star is a
  blackbody, bands are top hats, throughput is grey, noise is plain Poisson
  (stapledons-design `physics/observation.md` §5 lists every simplification).
- Science claims from `belief`. Its table is a game's model of how often each
  kind of world shows each signal.
- A detection radius. Nothing here returns "this telescope sees N
  light-years" except as the output of a budget you state.

## Units and conventions

- **Two unit systems, one per job.** `lightcone` is c = 1 in light-years and
  years. `photon`, `link` and `wasteheat` are SI, and every parameter name
  ends in its unit: `distanceM`, `apertureM`, `tempK`, `eirpW`, `bandwidthHz`,
  `phaseRad`, `...Arcsec2`. Convert a distance with `constants.lightYearM()`
  or `parsecM()`. Rates are counted photons per second in one resolution
  element.
- **Phase angle** is star–planet–observer: 0 at full phase, π/2 at quadrature.
- **A belief** is eight probabilities in `stateIndex` order (Sterile,
  Microbial, Complex, PreTech, Technological, Remnant, Transcended, Ecocide,
  the order of `sunholo/worlds` `PlanetState`), summing to 1.
- **An `Observation`** is `{signal, detected, snr}`. For a detection, `snr` is
  the detection's SNR. For a non-detection it is the SNR the instrument would
  have reached had the signal been there (from `photon` or `link`).
- **`lightcone`: c = 1. Light-years, years**, the galaxy (rest) frame, float64.
- **Home is the origin.** Every position is measured from it.
- **heading** is a unit vector along the ship's velocity; **phi** is its
  rapidity (β = tanh φ), 0 ≤ φ ≤ 700.
- **Pass 1 − β, never compute it.** `catchUp` takes 1 − β; get it from
  `kinematics.oneMinusBeta(phi)` (exact at γ in the millions). `1.0 - beta`
  rounds to 0 near c.
- **At home** (|pos| < `atSolLy()` = 1e-12 ly) `earthRate` takes home's
  direction as −heading: leaving home reads e^−φ, continuous with just outside,
  and a ship at rest reads 1.

## Contracts are not checked unless you ask

Every `requires` and `ensures` in this package is checked only when the
program runs with `--verify-contracts`. In a normal run nothing stops a call
outside a function's domain, and the result is silently wrong, not an error.
Validate inputs yourself. The cases that matter:

- `posterior` with a prior that is not eight non-negative numbers summing to
  1: a short list gives a short, meaningless belief. Check `validBelief(prior)`.
- `planckPhotonRadiance`, `photonFlux`, `photonRate`, `planetBudget` with a
  band whose long edge × T exceeds 0.7 m K: the series stops at 2500 terms
  and the result is silently too small.
- `bandOf` with a width below 1e-13 of the centre, or `resolutionElement`
  with R above 1e12: the two edges can round to the same wavelength and the
  band holds no photons. Check `narrowBandOk(centreM, widthM)`.
- `timeToSnrS` with a signal rate of 0, or any rate, distance or aperture
  that is negative or zero: division by zero or a negative time.
- `integratedSnr` and `reachM` with B t < 1: the radiometer equation does
  not hold there.
- `wasteHeatExcess` with γ ≥ 1, and `wasteHeatFractionFor` with an excess
  above `maxExcessRatio()` (1e12) × K: the fraction rounds to exactly 1.

## Pitfalls

- `triangleExcess` is not the wait when b lies on a beam's ray: a port beyond
  a or between home and a gives an excess of 2|a| or more, but home is already
  aiming along that ray. Test coverage with `onBeamLine` and pass it to
  `linkWindow` as `covered`.
- `covered` is the beam home was aiming when the plan was sent (the previous
  plan's port), not the one it aims at when the ship arrives: by then home has
  usually heard the new plan, and every port would look covered.
- Choose `angTol` for the beam, not for float64: the atan2 form resolves
  angles down to about 1e-15 rad, so 1e-7 rad (about 4 AU off a 40 ly ray) is a
  physical choice.
- `onBeamLine` excludes home itself and the far side of home (p · port ≤ 0).
- `linkWindow` needs the leg's galaxy time T from your journey model; at high
  γ, T ≈ |ab| and the wait is the triangle excess.

- `planetBudget` is the photon budget only. It will give an integration time
  for a planet inside the inner working angle (OB-19); test `observable`
  first, and compare the contrast with `noiseFloorContrast`.
- `photon.snr` is the SNR of the planet's continuum in one resolution
  element, not of an absorption band. What a spectrum means is `belief`'s job.
- The band integral's domain is band edge × T ≤ 0.7 m K (121 µm at 5772 K).
- Zodiacal light does not depend on aperture or distance. Pass `noZodi()` for
  none, or set `localLevel: 0.0` for a ship in interstellar space.
- `linkSnr` is one channel after one coherence time (t = 1/B). Use
  `integratedSnr` for longer; it needs B t ≥ 1. The budget assumes the
  transmitter points at you for the whole integration: whether it does is a
  likelihood (`belief`'s `Leakage` row), not a budget.
- `wasteHeatExcess` needs γ < 1.
- `belief`: record `O2CH4` or `O2` for one spectrum, never both. Looks at the
  same signal saturate at the table's value; different signals multiply.
- `Beacon` and `Leakage` (narrowband) are not capped (from 0.3.0): two
  detections of one world are read as a confirmation, so record a second
  detection only when it matches the first one's frequency window; an
  unrelated hit at the same world is no evidence either way, so leave it out.
  For a miss, `snr` is the SNR the look would have reached on the signal seen
  before (a persistent transmitter at that flux): a non-repeat at a reachable
  SNR makes the candidate fall back. A miss at SNR 0 says nothing. Record a
  narrowband detection only at S/N 10 or more (`searchThresholdSnr`): below it
  the reference search's own noise makes it worthless (OB-152..OB-155).
- `belief` does not import `sunholo/worlds`. Its `State` has the same
  constructor names; import one set of constructors and map by `stateIndex`.
- `posterior`'s `movedMost` is an index into the list you gave (−1 if nothing
  moved the prior). If the same observation appears more than once it is the
  lowest such index, so the index changes when you reorder the list, though
  the observation it names does not.
- Any number of looks is safe: `posterior` sums log-odds per signal, so 250
  looks at the cap neither underflow nor fall back to the prior; narrowband
  log-ratios are clamped at +-700 (e^-700 is 1e-304).

## Example

```ailang
import pkg/sunholo/observe/lightcone (earthRate, linkWindow, onBeamLine)
import pkg/sunholo/relativity/kinematics (rapidityOfOneMinusBeta)

-- 40 ly out, cruising straight away at beta = 0.999999: 7.0711e-4
earthRate({x: 40.0, y: 0.0, z: 0.0}, {x: 1.0, y: 0.0, z: 0.0}, rapidityOfOneMinusBeta(0.000001))
-- re-planned at a port 40 ly out to one 30 ly off at a right angle: wait 60 yr
linkWindow({x: 40.0, y: 0.0, z: 0.0}, {x: 40.0, y: 30.0, z: 0.0}, 30.0, false)
```

```ailang
import pkg/sunholo/observe/constants (pi, auM, parsecM, lightYearM, earthRadiusM, snrHint)
import pkg/sunholo/observe/photon (sunBlackbody, planetContrast, planetBudget, timeToSnrS,
  referenceInstrument, referenceZodi)
import pkg/sunholo/observe/link (reachM, referenceDishAreaM2, referenceTsysK)
import pkg/sunholo/observe/belief (HostM, O2, posterior, pLife)

-- An Earth twin at 10 pc in the O2 A element (0.76 um, R = 140): 20.68 hours to a hint
let c = planetContrast(0.2, earthRadiusM(), auM(), pi() / 2.0);
let b = planetBudget(sunBlackbody(), c, 10.0 * parsecM(), 0.00000076, 140.0, referenceInstrument(), referenceZodi());
timeToSnrS(snrHint(), b.signal, b.background, b.dark) / 3600.0
-- A 2e13 W radar, 100 m dish, 1 Hz, 1 s: SNR 1 at 376.3 ly
reachM(2e13, 1.0, referenceDishAreaM2(), referenceTsysK(), 1.0, 1.0, 1.0) / lightYearM()
-- O2 alone, strong, around an M dwarf: P(life) 0.0995 -> 0.19 (abiotic O2 is the false positive)
pLife(posterior([0.90, 0.07, 0.02, 0.004, 0.003, 0.002, 0.0005, 0.0005], HostM, [{ signal: O2, detected: true, snr: 10.0 }]).p)
```

## Tests

`ailang test --package .` (and `--strict-bytecode`) runs:
- `lightcone_test.ail`: RS-26..RS-37 against closed forms, the at-home guard,
  the 1e-8 rad resolution and the α Cen news epoch.
- `constants_test.ail`: every constant, bit for bit.
- `photon_test.ail`, `link_test.ail`, `wasteheat_test.ail`: every row
  OB-1..OB-52 of stapledons-design `physics/observation.md`, each passing when
  the computed value rounded to the row's printed significant figures equals
  the printed value; and the band integral against Simpson's rule.
- `ladder_test.ail`: rows OB-119..OB-150 (dwell, track, on-signal time, coded
  reach, crossings, the scanning beacon).
- `seti_test.ail`: rows OB-151..OB-167 (trials, false alarms, the interference
  rate, the confirmation window, the likelihood ratios and the posteriors they
  give), the normal tail against known values, order independence.
- `lens_test.ail` (from 0.4.1): the dark lens against onAxisGain far out and
  the second-order deflection near in, the fall against its Newtonian limits
  and its inversion.
- `encounter_test.ail`: every cell of the stapledons-design premise table's
  tidal kicks (10 M☉, 5 to 100 AU, 45 to 300 km/s).
- `lens_test.ail` (from 0.5.0): proposed rows OB-197..OB-201, the corona-limited
  S/N and its scalings, another star's corona, the blur and point rates and
  which applies, the image's size.
- `techno_test.ail`: proposed rows OB-202..OB-206 (CF4 production and decay,
  how long a remnant keeps it, the photon ratio, the gas-to-O2 times, Loeb &
  Turner's unit, the reading times through the Sun's corona and a hole).
- `survey_test.ail`: proposed rows OB-207..OB-213 (0.6.0 adds OB-210..213: hovering, circling, hops,
  the long-tour estimate and blind pointing; the chord, the
  nearest-neighbour order, the Sun's reflex, the image's drift, the hold).
- `belief_test.ail`: the posterior sums to 1, no observations return the
  prior, the false-positive bound, quiet worlds, order independence, and
  hundreds of looks without underflow; from 0.8.0 the gas fade's check values
  (OB-215..OB-217) and the faded row's mean over the time since the end.
- `flash_test.ail` (from 0.9.0): OB-233..OB-235 (strike flash apparent magnitude
  at 10 ly, +5 mag scaling at 10x distance, physical flux ratio over a Sun-like
  host `3.428e-6`, and finite flux corners).

`_smoke.ail` prints `OK: ...` in a clean workdir, and its `linkProbe`,
`budgetProbe`, `beliefProbe`, `lensProbe`, `darkProbe`, `technoProbe`,
`fadeProbe` and `flashProbe` must print identical bytes on the strict VM
and the interpreter.


## Imaging and altitude loads (0.10.0, OB-218–232)

`imaging` is pure SI: lengths in metres, time in seconds, angles in radians.
`discResolutionElements` uses Rayleigh diffraction. `deconvolutionPenalty`,
`lensImageTimeS` and `snrPixels` implement the Toth & Turyshev 2021
deconvolution model. `lensImagePixels` returns the continuous minimum of
the sampling cap and S/N cap, including fractional and zero values. Supply
the actual hold time (600 s for the short solar look) and S/N per root
second from `lens.coronaLimitedSnrPerRootS` or `darkLensSnrPerRootS`.

```ailang
import pkg/sunholo/observe/imaging (imagingClass, Exposure, WholeDisc, Resolved)

-- 5.423 m image within a 10 m sample gives WholeDisc.
imagingClass({ seconds: 7776000.0, sPerRootS: 14455.0, snrR: 5.0 }, 5.423, 10.0)
```

Zero exposure also gives `WholeDisc`; at or above one sampling element a
positive exposure gives `Resolved(n)`, even if the earned n is below one.
Lengths, n for inversion, and target S/N must be positive; exposure time
and S/N per root second are nonnegative (strictly positive S for time
inversion).

`lightCurve(Budget, targetSnr)` computes S/N in one hour, continuous turns
to target, and complete turns with a minimum of three. A day corresponds
to one turn in the 24-hour rotation fixtures. Use `photon.observable` to
check the inner working angle independently. `kernelWeight` clips both
visibility and illumination; `kernelFwhmRad` takes phase in [0, π].
`groundResolution` returns Rayleigh diffraction and the root-sum-square
with caller-supplied nonnegative seeing. Diffraction sets the processed
limit. `pixelScaleM` divides a positive field by a positive pixel width.

`survey` adds `floatDensityKgM3`, `floatAltitudeM`, `orbitDrag`,
`holdAgainstWind`, `deorbitToFloat` and `climbFromFloat`. Density and force
delegate to relativity 0.15.0's bubble module. Load fields are N, kg/s and W;
burn fields are m/s, kg and J. Mass and radius are positive, density
nonnegative, signed wind accepted. Float altitude uses log interpolation
inside positive ordered 100/110 km anchors. U.S. Standard Atmosphere 1976,
Table I geometric altitude, metric units supplies 5.604e-7, 9.708e-8,
2.803e-12 and 3.561e-15 kg/m³ at 100, 110, 400 and 1000 km respectively.
These are explicit inputs. The interpolation is a game definition. The
transfer uses caller-supplied positive GM (Earth fixture 3.986004418e14
m³/s²), radius, effective mass and nonnegative prograde air speed.
The reference air co-rotates once per 86164 s; the unrounded float height
is about 104867.4 m. Climb air speed cannot exceed local circular speed.

Tests are `imaging_test.ail` and `imaging_surface_test.ail` (interpreter
and `ailang test --strict-bytecode`). The independent stdlib oracle lives
in the game workspace at `tools/view_bank_imaging_ref.py --check`.
`_smoke.ail` exposes the pure `imagingProbe(n)` with 24 fixed values and
four values per sample for byte-identical interpreter and strict VM output.
Domain contracts are checked under `--verify-contracts`.

**Astrometric microlensing (`microlens`, 0.11.0, OB-236..OB-242):** angles in mas,
proper motions in mas/yr, distances in pc, masses in M_sun.

```ailang
import pkg/sunholo/observe/microlens (einsteinAngleMas, parallaxMas, properMotionMasYr,
  astrometricPassages, passagesAt, passageDepthPc, expectedFindsWithin, gaiaBands, sharperBands, lensMassSun, shellNewShare)

einsteinAngleMas(7.0, parallaxMas(15.0))                     -- 61.65 mas
passagesAt(7.0, 50.0, 15.0, 5.0, 5.0, gaiaBands())          -- 0.2037 stars shifted past 5 sigma in 5 years
passagesAt(7.0, 50.0, 15.0, 5.0, 5.0, sharperBands(gaiaBands(), 10.0))  -- 1.862
expectedFindsWithin(1.6e-4, 30.66, 7.0, 50.0, 5.0, 5.0, gaiaBands(), 200)  -- 2.156 holes within 100 ly
lensMassSun(31.53, 180.45)                                  -- 0.6765 (Stein 2051 B, Sahu et al. 2017: 0.675 +- 0.051)
shellNewShare(300.0, 50.0)                                  -- 0.1247 of a second 300-ly sphere is new
```

`astrometricPassages` is a first estimate: a star counts when its shift, or the shift's
change over the watch once the track is shorter than the static reach, exceeds kSigma
times its band's precision; the lens's track sweeps pi r^2 + 2 r mu T of each band's sky.
The star's own motion is not fitted jointly and the sky is uniform (use `denserBands`
toward the plane). In the static limit it is Dominik & Sahu 2000's astrometric rate,
the photometric one times theta_E / threshold (checked), and reproduces the per-lens rate
of Cushing et al. 2014 (AJ 147, 113, Appendix: about 0.05 a year; 0.04886 here). The dynamic
branch uses end-of-mission precision, which may flatter short watches (Belokurov & Evans 2002
use single-epoch precision). `gaiaBands` are Gaia DR3's
counts with Lindegren et al. 2021's end-of-mission precisions, rounded per band.
Tests are `microlens_test.ail` (OB-236..OB-244; interpreter and `--strict-bytecode`);
`_smoke.ail` exposes `microlensProbe(n)` (11 fixed values, 11 per sample) for byte parity.

## Credits

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Cephes Math Library](https://www.netlib.org/cephes/) 2.8, as kept in SciPy 1.18.1 (xsf) | ported from | cephes.ail: Bessel functions J0 and J1, and ln erfc; changes are listed at the top of the file | Stephen L. Moshier; SciPy Developers | [BSD-3-Clause](https://github.com/scipy/xsf/blob/main/LICENSES_bundled.txt) |

The papers behind each formula are named in the module comments and in the test names. This package is not affiliated with or endorsed by any project or person named here.

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/observe) holds the table for programs.

## Third-party notices

The package as a whole is under Apache-2.0; `cephes.ail` contains code under the licences below.

### Cephes

```text
Name: Cephes
Files: include/xsf/cephes/*
License: BSD-3-Clause
  Distributed under 3-clause BSD license with permission from the author,
  see https://lists.debian.org/debian-legal/2004/12/msg00295.html

  Cephes Math Library Release 2.8:  June, 2000
  Copyright 1984, 1995, 2000 by Stephen L. Moshier

  This software is derived from the Cephes Math Library and is
  incorporated herein by permission of the author.

  All rights reserved.

  Redistribution and use in source and binary forms, with or without
  modification, are permitted provided that the following conditions are met:
      * Redistributions of source code must retain the above copyright
        notice, this list of conditions and the following disclaimer.
      * Redistributions in binary form must reproduce the above copyright
        notice, this list of conditions and the following disclaimer in the
        documentation and/or other materials provided with the distribution.
      * Neither the name of the <organization> nor the
        names of its contributors may be used to endorse or promote products
        derived from this software without specific prior written permission.

  THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
  ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
  WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
  DISCLAIMED. IN NO EVENT SHALL <COPYRIGHT HOLDER> BE LIABLE FOR ANY
  DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
  (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
  LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
  (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
  SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

### SciPy (xsf)

```text
BSD 3-Clause License

Copyright (c) 2024, SciPy

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

### SciPy

```text
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above
   copyright notice, this list of conditions and the following
   disclaimer in the documentation and/or other materials provided
   with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived
   from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```
