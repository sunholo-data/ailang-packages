# sunholo/observe

Pure observation maths for AILANG: what reaches an observer, when, and what
it means.

- **When** (c = 1): when the light from a static source reaches an observer
  (the light cone), how long a signal takes to catch a ship on a straight
  cruise, the triangle excess and link window of a plan relayed via home,
  whether a point lies on a beam's ray from home, and the home rate (Doppler
  factor for home's direction).
- **How much** (SI): photons from a star or a planet into a telescope, the
  planet's contrast, zodiacal background, SNR and integration time, the inner
  working angle; how far a radio transmitter is heard; how much waste heat
  brightens a star in the infrared.
- **What it means** (a game model): Bayes over eight planet states from
  detections and non-detections, with their false positives.

```sh
ailang install sunholo/observe
ailang pkg-docs sunholo/observe   # AGENT.md: usage, units, pitfalls
```

- `lightcone`: `seenAt`, `catchUp`, `triangleExcess`, `onBeamLine`,
  `linkWindow`, `earthRate`, and the vector helpers `sub` and `cross`.
- `constants`: h, c, k, AU, parsec, light-year, jansky, mas, nominal solar,
  Earth and Jupiter values, `snrHint`, `snrStrong`.
- `photon`: `photonRate`, `planetContrast`, `lambertPhase`, `zodiRate`,
  `backgroundRate`, `snr`, `timeToSnrS`, `iwaLimitDistanceM`, `observable`,
  `planetBudget`, and the reference instrument.
- `link`: `sefdWm2Hz`, `linkSnr`, `integratedSnr`, `reachM`, `eirpFromErpW`.
- `wasteheat`: `wasteHeatFactor`, `wasteHeatExcess`, `wasteHeatFractionFor`.
- `flash` (0.9.0): `solarLuminosityW`, `apparentMagnitude`, `fluxOverHost`,
  `fluxOverSun`: Sun-referenced apparent magnitude and physical host-star flux
  ratio of a transient strike flash (OB-233..OB-235).
- `ladder`: `beamFraction`, `dwellTrackedS`, `onSignalS`, `litShare`,
  `expectedCrossings`, `codedReachM`, `beaconRevisitS`: how long and how often
  a transmitter's beam is on a receiver (OB-119..OB-150).
- `beacon`: `targetsInSweep`, `listRevisitS`, `insideBeam`, `hearChance`: a
  beacon working through a list of target stars (Benford et al. 2010,
  OB-188..OB-196).
- `lens`: `focalDistanceAu`, `onAxisGain`, `averagedGain`,
  `solarPlasmaNearestFocusM`, `lensedLookSnr`: a star as a gravitational lens,
  and where the Sun's corona moves its radio focus (OB-168..OB-187). From
  0.4.1 a black hole as a lens (`darkLensFocusImpactRs`, `darkLensGainAt`,
  with the exact deflection) and a radial fall onto it (`freeFallProperTimeS`,
  `freeFallStartRs`, `freeFallBetaAt`).
- `encounter`: `tidalKickMs`, `earthKickFraction`: the kick a passing mass
  gives a planet orbiting its star (the impulse approximation).
- From 0.5.0, `lens` counts the Sun's corona as the noise
  (`coronaLimitedSnrPerRootS`, Turyshev & Toth 2020) and a black hole's
  coronaless photons (`darkLensSnrPerRootS`); `techno`: industrial gases (Lin
  et al. 2014: CF4 outlasts its makers by hundreds of thousands of years),
  night lights (Loeb & Turner 2012) and how long a lensed look needs to read
  them; `survey`: the focal-sphere tour (chords, a nearest-neighbour order; from 0.6.0 hovering,
  circling, hops at a chosen speed, long-tour estimates and blind pointing)
  and what holding a focal point costs (OB-197..OB-209, proposed).
- `seti`: `gaussTail`, `searchTrials`, `falseAlarm`, `soiRatePerLook`,
  `narrowbandLogLr`: what a narrowband radio detection is worth, from
  Breakthrough Listen's measured interference and confirmation by
  re-observation (OB-151..OB-166).
- `belief`: `likelihood`, `confidence`, `posterior`, `pLifeCeiling`. A game
  model: every number in it is a design value, not a measurement, except the
  narrowband path, which reads `seti`. From 0.8.0 the long-lived gas row of an
  ended world fades with the time since the end, at CF4's half-life
  (`gasFadeOf`, `likelihoodRowFaded`, `posteriorFaded`, `evidenceFaded`; OB-215..OB-217).

Units: `lightcone` uses light-years, years, the galaxy frame, home at the
origin. `photon`, `link` and `wasteheat` use SI, with the unit in every
parameter name; their check values are the stapledons-design observation
registry's OB-1..OB-52. The Doppler
factor comes from [sunholo/relativity](../relativity/) (`optics`), and 1 − β
from its `kinematics.oneMinusBeta`; neither formula is repeated here.

It was built for the Stapledon's Voyage rebuild (Earth's signal, R3), where
every number on the comms console has to be physically right. The check values
are the stapledons-design relativity spec's RS-26..RS-37. It is pure, with the
same bits on the strict bytecode VM and the interpreter.
