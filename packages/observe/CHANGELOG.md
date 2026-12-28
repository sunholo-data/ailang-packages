# Changelog

## 0.13.0

New code for the Bessel functions and the normal tail. Names, arguments and import paths stay the same.

- `cephes` (new): `besselJ0`, `besselJ1` and `lnErfc`, ported from the Cephes Math Library as kept
  in SciPy 1.18.1 (BSD-3-Clause). The licence notices are in `AGENT.md`.
- `lens.besselJ0` and `lens.besselJ1`, and with them `averagedGain`, use it. The absolute error falls
  from about 1e-8 to about 1e-16.
- `seti.logGaussTail` and `seti.gaussTail`, and with them the false alarm, detection and likelihood
  functions and `belief`, use `lnErfc`. The relative error falls from about 1e-7 to about 1e-15.
- **Results change in the digits beyond those errors.** Update any stored exact values.
- `cephes_test.ail` holds results printed by SciPy 1.18.1; `tools/compare_scipy.py` in the repository
  produces them.

## 0.12.0

Feature, additive: two pure optical-beam functions in `sunholo/observe/link`
(stapledons-godot `design_docs/planned/r3/loop-exposure-report.md` §4, "Optical (beams)";
check rows OB-245..OB-249). Pure, zero effects, strict VM and interpreter byte parity
(`_smoke.linkProbe`). Nothing existing changes; `sunholo/relativity` stays at `0.15.0`.

- `photonRateMono(eirpW, distanceM, lambdaM, areaM2, throughput)`: monochromatic (a laser line)
  photon rate in photons/s, `fluxWm2(eirpW, distanceM) * areaM2 * throughput * lambdaM / (h c)`
  (OB-245: 1 GW 10 m laser at 1 um from 1000 ly into a 10 m aperture at tau = 1 gives
  `3.4694e5` photons/s, scaling linearly with throughput and receiver area; OB-246:
  `2.1684e8` photons/s at 40 ly; OB-247: inverse-square ratio `(40/1000)^2`).
- `airyFirstNullRad(lambdaM, apertureM)`: half-angle of the first null of a uniformly lit
  circular aperture, `1.21967 * lambdaM / apertureM` rad (OB-248: `1.21967e-7` rad at 1 um
  for 10 m; OB-249: 10 km aperture spot diameter at 0.1 ly is `230.8 km`).

## 0.11.0

Feature: a new module, `sunholo/observe/microlens`, for finding a lone black hole by the
way it moves the stars behind it (stapledons-godot R3-LOOP-SEARCH §A3, §A5, ledger D-217;
check rows OB-236..OB-242, and OB-243/OB-244 as check rows on the existing lens and survey
functions for a white dwarf). Pure, zero effects, strict VM and interpreter byte parity
(`_smoke.microlensProbe`). Nothing existing changes; relativity stays at 0.15.0.

- `kappaMasPerSun()` = 4 G M_sun / (c^2 AU) = 8.144 mas; `einsteinAngleMas(M, piRel)`
  (OB-236: 7.1 M_sun, pi_rel 0.4634 mas gives 5.176, against Sahu et al. 2022's 5.18 +- 0.51
  for OGLE-2011-BLG-0462); `lensMassSun(thetaE, piRel)`, its inverse (OB-241: Stein 2051 B,
  31.53 mas and 180.45 mas give 0.6765 M_sun, against Sahu et al. 2017's 0.675 +- 0.051).
- `astrometricShiftMas(thetaE, u)` = theta_E u / (u^2 + 2) and `farShiftMas` (OB-237: the
  peak 1.831 mas for 5.18 mas; Proxima Centauri at 1.6" and 0.5", 0.477 and 1.53 mas, against
  Sahu et al. 2014's predicted 0.5 and 1.5).
- `photometricRatePerYr` = 2 theta_E mu Sigma (OB-238: 2.919e-4 a year for 7 M_sun at 15 pc,
  50 km/s, over Gaia's 1.8e9 stars).
- `StarBand`, `gaiaBands()` (Gaia DR3 counts by G band, Lindegren et al. 2021's precisions),
  `sharperBands`, `denserBands`; `astrometricPassages(thetaE, mu, years, kSigma, bands)`, a first
  estimate of the stars a lens shifts past kSigma during a watch (OB-239: 0.2037 in 5 years
  for the same lens, 1.862 at ten times Gaia's precision). Its static limit equals Dominik &
  Sahu 2000's astrometric rate (the photometric rate times theta_E / threshold), checked,
  and its per-lens rate reproduces Cushing et al. 2014's (AJ 147, 113, Appendix, Gould): 0.04886
  against about 0.05 stars a year for a lens at 10 pc, 0.5"/yr, 0.12 stars per arcsec^2, 0.2 mas.
  `passagesAt`, `passageDepthPc` (the distance to one expected passage) and
  `expectedFindsWithin` (a population integral: 0.9434 and 2.156 holes within 100 ly in 5
  years at 7e-5 and 1.6e-4 per pc^3).
- `nearestMedianPc(n)` = (3 ln 2 / 4 pi n)^(1/3) and `chanceWithin` (OB-240: 13.32 and 10.11 pc).
- `shellNewShare(r, d)` (OB-242: 0.6875 at d = r, 0.1247 at 50 of 300).

## 0.10.0

Feature: additive pure imaging and survey APIs for OB-218..OB-232
(Stapledon’s Voyage R3-LOOP-VIEW-BANK-IMAGING). Relativity is pinned to
0.15.0 for direct reuse of bubble.floatDensity and bubble.windForce.

- Imaging: Rayleigh disc resolution, deconvolution penalty, exposure inversion,
  continuous sampling-capped pixels and WholeDisc/Resolved classification.
- One-hour photometry and complete turns, illumination kernel and FWHM,
  diffraction/seeing resolution and master pixel scales.
- Survey: explicit-density orbit drag and wind loads, log-interpolated float
  altitude, and impulsive deorbit and climb burns with supplied GM and air speed.
- Independent stdlib Python game oracle and 54 named package checks, with
  strict VM/interpreter tests and byte parity via _smoke.imagingProbe.
  Physics remains unrounded; atmosphere anchors are caller inputs.

## 0.9.0

Feature: additive `sunholo/observe/flash` module for relativistic strike-flash
apparent magnitude and physical host-star contrast (Stapledon's Voyage
R3-LOOP-LANDING-CONTACT M1.4; check rows OB-233..OB-235). Pure, zero effects,
strict VM and interpreter byte parity (`_smoke.flashProbe`). Keeps
`sunholo/relativity` pinned at `0.14.1`; all prior exports and tests are
unchanged.

- `solarLuminosityW()` (`3.828e26 W`, IAU 2015 nominal).
- `apparentMagnitude(e, fRad, tau, dLy)` = `-26.74 - 2.5 log10(F / 1361)` with
  `F = e fRad / [4 pi (dLy ly)^2 tau]` (W/m^2), returning the raw unrounded
  Sun-referenced magnitude on the solar V scale, not a true bolometric one (OB-233: `15.9 mag` for `4.374e23 J` at `fRad = 0.30`,
  `tau = 100 s`, `dLy = 10 ly`; OB-235: `25.5 mag` for `6.346e19 J` / `15 Gt`).
- `fluxOverHost(e, fRad, tau, hostLumW)` and `fluxOverSun(e, fRad, tau)`: exact
  distance-independent physical flux ratio `(e fRad / tau) / hostLumW` avoiding
  display-rounded magnitude contrast drift (OB-234: `3.428e-6` over a Sun-like
  host).

## 0.8.0

Feature (stapledons-godot loop lab departure 19; ledger D-201, Mark 2026-12-16: the pure option,
"a remnant row that falls with the time since the end, at CF4's lifetime"). New in `belief`;
nothing existing changes (`likelihoodRow`, `likelihood`, `posterior` keep their bits).

- **The ended states' long-lived gas fades.** The IndustrialGas row gives Remnant 0.15, Ecocide
  0.30 and Transcended 0.05 whenever the makers ended. CF4 (techno.cf4Ppt, Lin et al. 2014: 35 ppt
  in 57 years, half-life 50,000 years) stays at or above 1 PAL for
  `industrialGasLastsYr(L)` = `techno.cf4LastsYr(L, 1)` = t_half log2((C(L) - C0) / (C_E - C0))
  years after L years of industry, then cannot be read: 40,498 years for a century, 206,145 for a
  millennium, 515,276 at the steady state, none under 57 years (OB-215). `industrialGasAt(host,
  state, L, t)`: an ended state's row entry while t <= V, the misread rate (the Sterile entry,
  0.001) after; the row's numbers stand at t = 0 (OB-216).
- **Marginalised over the time since the end.** The observations' likelihood is linear in the
  chance p, so the exact marginal replaces p by its mean, n + (p0 - n) f. `GasFade` holds f per ended
  state and `complexTraces`, the share of Complex worlds that are a collapse whose traces have gone
  but whose gas is still there (their entry is the Remnant's). `gasFadeOf(GasEpoch)` computes it in
  sunholo/worlds' epoch model (time since the end uniform on [0, W/2 - L], traces log-uniform on
  [lo, hi]; `cappedLogUniformMeanYr` restates worlds' traceCappedMean). At worlds' baseline (W 5e9,
  traces 1e3..1e7) and L = 1e5: remnant 0.198063, ecocide and transcended 1.97817e-4, so the
  Ecocide entry falls from 0.30 to 0.0010591 and the Remnant's to 0.030511 (OB-217).
- **Using it.** `likelihoodFaded`, `likelihoodRowFaded`, `posteriorFaded(prior, host, obs, f)`,
  and `evidenceFaded(host, obs, f)`: the eight states' likelihoods of the observations up to one
  factor that depends on the observations alone, so vectors under different universes' fades can
  be mixed (sum of share x evidence). `noGasFade()` gives 0.7.0's row and posterior, bit for bit
  (tested). Check rows OB-215..OB-217 (proposed).

## 0.7.0

Breaking, by the measure (the Signal type and the contracts on signals() and signalIndex change) (stapledons-godot loop lab; ledger D-200, Mark 2026-12-16: a belief row for short-lived
gases, the pure option of D-196's departure 3). New in `belief`: the signal `ShortLivedGas` (an
industrial gas that decays within a century, CFC-11: lifetime 52 years) and its likelihood row,
`[0.001, 0.001, 0.001, 0.002, 0.40, 0.002, 0.01, 0.01]`: made by the same polluting technological
worlds as `IndustrialGas` (0.40), gone within about a century of the end (Remnant 0.002, Ecocide
0.01). A world that shows a long-lived gas alone is weighed as possibly a remnant; one that also
shows the short-lived gas, as its makers there when the light left. `signals()` has 11 entries;
existing rows and their indices are unchanged. Code that matches `Signal` exhaustively needs the
new case. Check row OB-214 (proposed).

## 0.6.0

Feature (stapledons-godot R3-LOOP-LAB §1.6; ledger D-196, Mark 2026-12-15: "a black hole is the
galaxy's observatory"). New functions in `survey`; nothing existing changes. Check values pinned as
proposed rows OB-210..OB-213.

- **Hovering and circling.** The lens's gain does not depend on where along the focal line the
  telescope sits, so a ship need not fall: `hoverAccelMs2`, `hoverDvPerDayMs` (OB-210: 10 M☉ at
  2.688 AU, 8.205e-3 m/s², 708.9 m/s a day, 2.365e-6 kg a day for 1 kg of effective mass through
  `photonDriveMassKg`), `circularSpeedMs`, `orbitPeriodS`, `planeChangeDvMs` (OB-211: 57.45 km/s,
  1.394 years; 90 degrees, 81.24 km/s, 2.710e-4 kg).
- **Hops at a chosen speed.** `hopMassKg(mEff, beta)` = mEff 2 atanh(beta) (accelerate and brake;
  OB-212: 0.02000 kg at 0.01 c, 2.966 kg at 0.902 c), `hopTimeS(L, beta)` = L / (beta c).
- **Tours too long to order.** `nnTourLengthEstimate(r, n)` = 0.8905 sqrt(4 pi r² n) + 2 r:
  Beardwood, Halton & Hammersley 1959's 0.7124 (Percus & Martin 1996) for the shortest tour of n
  uniform points, 25 % more for nearest neighbour (Johnson & McGeoch 1997). OB-212: 46,036 and
  1,339,732 stops on the 2.688 AU sphere, about 1,826 and 9,828 AU. An estimate, labelled.
- **Pointing at an unknown orbit.** `orbitImageRadiusM` = a z / z0 (OB-213: 1 AU at 30 pc maps
  14,600 km out at 603.9 AU); `offImageDwellS`: off its image the planet's light falls as the
  point-spread envelope, 1/rho, so a corona-limited lens needs (thr 2 rho / (S R))² seconds (the Sun,
  a habitable zone to 1.67 AU at 30 pc: 4.858 years) and a dark one thr² 2 rho / (S² R) (the hole,
  100 ly out: 0.009390 s). The parent star's light is assumed masked by its place on the ring
  (Turyshev et al. 2018).

## 0.5.0

Feature (stapledons-godot R3-LOOP-LAB §1.6; ledger D-196, Mark 2026-12-15: a deep lens survey that
reads technosignatures, pure physics first). Two new modules, `techno` and `survey`, and new functions
in `lens`; nothing existing changes except one edge case of `onAxisGain` (below). The
`sunholo/relativity` pin stays 0.14.1. Check values are pinned in the tests as proposed rows
OB-197..OB-209 for stapledons-design `physics/observation.md`. Every source was opened on 2026-12-15.

- `lens`, **the corona as the noise.** `lensedLookSnr` (0.4.0) scales Turyshev et al. 2018's
  "spectroscopic SNR (10^3 in 1 sec)", the planet's own photon noise with the planet treated as a
  point. Turyshev & Toth 2020 (PRD 102, 024038; arXiv:2002.06492, §V.E-F, Appendix A) treat it as
  the extended source it is and count the corona in the Einstein ring's λ/d annulus, "the dominant
  source of noise". `coronaNoiseBracket(zM)` and `coronaLimitedSnrPerRootS(zM, apertureM, distanceM,
  radiusRelEarth, brightnessRelEarth)` are their Eq. 124-126: 1.239 per root second for 1 m at 650 AU
  and 30 pc (OB-197), 31.67 for 10 m at 603.9 AU (OB-198), 800 times below the 2018 figure. It is
  linear in the planet's radius and surface brightness and inverse in its distance (the blur, Eq. 121).
  `lensedLookSnr` is kept unchanged. `starCoronaSnrPerRootS` assumes another star's corona is the
  Sun's in the star's own units: sqrt(M/R)/(T/T_sun)² times the Sun's S/N at the same b/R.
- `lens`, **a dark lens's photons.** `blurPhotonRate` (Eq. 121 with the lens's own r_g),
  `pointPhotonRate` (Eq. 123 × `averagedGain`), `darkLensPhotonRate` (the smaller: the blur while the
  planet's image is wider than the aperture, the point rate once it fits; OB-199: the Sun at 650 AU
  gives the blur's 8.01e4, its point rate would be 1.068e8), `darkLensSnrPerRootS` = sqrt(Q): a black
  hole has no corona, so only the planet's shot noise (zodiacal light, lensed background stars and
  accretion light not modelled). OB-200: at the top of a 10 M☉ hole's 90-day fall an Earth twin 100 ly
  away images to 2.711 m, inside a 10 m telescope: 2.089e8 photons/s, 1.445e4 per root second.
  `imageRadiusM` = R z / z0 (OB-201: 670.0 m at 650 AU from 30 pc; the paper's "1.3 km" is the
  diameter).
- `techno` (new), **industrial gases** (Lin, Gonzalez Abad & Loeb 2014, ApJL 792, L7,
  arXiv:1406.3025). `cf4Ppt(industrialYears, yearsSinceEnd)`: their "very crude" constant production
  (40 ppt in 1950, 75 today: 35 ppt per 57 years) with CF4's "half-life ... ~50,000 years"; Earth's
  75 ppt after 57 years, ten times it after 1,166 (they say "roughly ~1000"), a ceiling of 591 PAL
  (OB-202). `cf4LastsYr`: after 10,000 years of industry CF4 stays at Earth's level for 367,800 years
  (OB-203); "the polluting civilization only needs to exist at any time in the past ~10^5 yrs".
  CFC-11 is short-lived (Lin: lifetimes from ~10^1 years): read only while it is made.
  `linDays(gas, pal)`: their Fig. 2, 10 PAL from the text (CF4 1.7 d, CCl3F 1.2 d; the abstract
  swaps them), 1 and 100 PAL read from the figure at 300 dpi (CF4 29 and 0.36 d, CCl3F 40 and
  0.24 d, about ±10 %); no curve below 1 PAL. `photonRatio` (6000 K: 186.6 times fewer photons per
  unit wavelength at 7.8 µm than 0.7 µm; Lin "~200", OB-204), `timeRelO2(gas, pal, hostTeffK)`: Lin's
  gas time over O2's at MIRI's efficiency (3 h × 0.15 / 0.6 = 0.75 h): CF4 54.4, CCl3F 38.4 at 10 PAL.
- `techno`, **night lights** (Loeb & Turner 2012, Astrobiology 12, 290, arXiv:1110.6181):
  `earthNightContrast` (present-day Earth's night against its day, "a factor ~6 x 10^5"),
  `lightsContrast`, `fEarthWm2` (their unit, 13.61 W m⁻², OB-205).
- `techno`, **the reading.** `readTimeS(threshold, depth, snrPerRootS)` = (threshold / (depth ×
  rate))², `continuumReadS`, `gasReadS`, `lightsReadS`, `featureSnr`. OB-206: through the Sun's corona
  the ship's 10 m reads an Earth twin's oxygen at 100 ly in 0.026 s and its CF4 at Earth's level in
  22 s; Earth's night lights would need 9.37e9 s (297 years); through the hole's dark lens, 4.31e4 s
  (12 hours). **A game approximation, labelled:** Lin's times are transmission spectra against a
  white dwarf; the transfer keeps each gas's strength relative to O2 and the host's spectrum, and
  ignores the planet's own thermal emission at 7.8-11.8 µm (which would shorten the gas reading) and
  the corona's mid-infrared spectrum (unmodelled). Night lights are a broadband contrast; Loeb &
  Turner's narrow-band filters on the lamps' lines are not modelled (the slow bound).
- `survey` (new), **the focal-sphere tour.** `focalPoint` (the antipode), `angleBetween` (atan2 form),
  `chordLength` (the ship flies straight: two worlds 90° apart through the Sun at 1.05 radii are an
  854.0 AU hop, the arc 11 % longer, OB-207), `arcLength`, `nearestNeighbourOrder`, `tourOrder`
  (repeated nearest neighbour from every start, ties to the lower index: a heuristic, not the shortest
  order), `orderTurn`, `tourLength` (out, chords, back).
- `survey`, **station keeping.** The Sun's reflex from Jupiter (NASA Jupiter Fact Sheet): 12.46 m/s on
  a 1.067 R☉ circle, 2.090e-7 m/s² (OB-208); an Earth twin's image at 650 AU from 30 pc drifts at
  3.128 m/s and turns once a year; holding it takes 0.07187 m/s a day, 2.4e-10 kg a day per kilogram
  of a photon drive's effective mass (OB-209): negligible. A target's proper motion is a constant
  drift (`focalDriftMs`), matched once.
- `lens`, `onAxisGain`: below a = 4π² r_g/λ = 1e-6 the series 1 + a/2. 1 − exp(−a) rounded to 0 below
  about 1e-16 and gave 0/0 (the derived property test `onAxisGain_property_3` caught it).
- `_smoke.ail`: `technoProbe` (VM = interpreter) and the 0.5.0 checks.

## 0.4.1

Feature (stapledons-godot R3-LOOP-LAB §1.7, the rogue black hole; ledger D-192). The rogue hole is
the game's gravitational lens and Earth's doom when it passes the Sun. New functions in `lens` and a
new module `encounter`; nothing existing changes, and the `sunholo/relativity` pin stays 0.14.1.
Check values are pinned in the tests; check rows for them are to be proposed for stapledons-design
`physics/observation.md` later. `observe` hosts `encounter` because it is the leaf package the game
can bump without a relativity cascade.

- `lens`, a dark lens (a black hole: no surface, no corona). `darkLensFocusImpactRs(zRs)`: the
  impact parameter (r_s) of the rays crossing the axis zRs behind the hole, alpha(b) = b/z with
  `relativity.geodesic.deflectionExact` (100 fixed bisection steps; weak field sqrt(2z)): 66.93 r_s at
  2190 r_s, 4472.87 at 1e7. `darkLensGainAt(massSun, zRs, lambdaM)`: the on-axis gain by stationary
  phase, 2π k r_s b² / (z² |1/z − α'(b)|), α' by a central difference; in the weak field exactly
  4π² r_s/λ, the large-argument `onAxisGain` (1.000165 × it at 1e7 r_s). At 2190 r_s, where the static
  tide across 100 m of a 10 M☉ hole is 0.1 g, the exact deflection raises it to 1.0111 × `onAxisGain`
  (1.179e12 at 1 µm; 5.585e6 at the hydrogen line, against 5.524e6), as the second-order deflection
  2/b + (15π/16)/b² predicts (1 + 15π/(64 b)).
- `lens`, a radial fall. `freeFallProperTimeS(massSun, fromRs, toRs)`: the faller's proper time from
  rest, the exact Schwarzschild cycloid (Misner, Thorne & Wheeler 1973, §31.4),
  (r_s/c) R^(3/2) [sqrt(x(1 − x)) + acos(sqrt x)], x = r/R, equal to the Newtonian fall time (R to 0:
  (π/2) R^(3/2) r_s/c). `freeFallStartRs(massSun, seconds, toRs)` inverts it: 10 M☉, 90 days to
  2190 r_s starts from rest at 1.3617733e7 r_s (2.688 AU). `freeFallBetaAt(fromRs, atRs)`: the speed a
  static observer measures, sqrt((R − r)/(r(R − 1))): 0.02137 at 2190 r_s.
- `encounter` (new): the tidal kick of a flyby in the impulse approximation and the distant tide
  (Spitzer 1958; Binney & Tremaine 2008, §8.2). `tidalKickMs(gm, passM, speedMs, orbitM)` =
  2GMa/(q²V), the largest kick relative to the primary; `earthKickFraction(massSun, passAu,
  speedKmS)` over Earth's 29.78 km/s (NASA Earth Fact Sheet). Every cell of stapledons-design
  `vision/premise-and-loop.md` §1's table reproduces (10 M☉: 5 AU at 45 km/s 53 %, 10 AU 13 %, 20 AU
  3.3 %, 30 AU 1.5 %, 100 AU 0.13 %; 10 AU at 100 km/s 6 %, at 300 km/s 2 %). The approximation fails
  when the passage time q/V is not short against the orbital period (10 AU at 45 km/s already lasts
  about a year); slower passes must be integrated.
- `_smoke.ail`: `darkProbe` (VM = interpreter) and the 0.4.1 checks.

## 0.4.0

Feature (stapledons-godot R3-LOOP-LAB §1.6, "beacons and the lens"; Mark, 2026-12-14). Two new
modules; nothing existing changes. Check values: proposed rows OB-168..OB-196 (stapledons-design
`physics/observation.md` §2.14, §2.15). Every source was opened on 2026-12-14.

- `lens` (new): a star as a gravitational lens (signals-and-instruments §4.4).
  `schwarzschildRadiusM`, `focalDistanceM` / `focalDistanceAu` (R / `relativity.schwarzschild.weakDeflection`,
  so F = R²c²/4GM: the Sun 547.8 AU, a K dwarf 357.9, an M dwarf 109.6, Proxima 106.7, Sirius A 777.3; the
  §4.4 table reproduces), `focusAtImpactM`, `onAxisGain` (4π² r_g/λ / (1 − e^(−4π² r_g/λ)): 1.166e11 for the
  Sun at 1 µm, 2.332e10 for 0.2 M☉, 2.405e11 for Sirius A), `besselJ0` / `besselJ1`,
  `averagedGain` (the gain a telescope of aperture d collects, μ0 [J0²(x) + J1²(x)], Turyshev & Toth 2017
  Eq. 143 as Hippke 2017 Eq. 8 quotes it: 2.869e9 for 1 m at 1 µm and 600 AU, the paper's 2.87e9),
  `equivalentApertureM` (53.56 km; Hippke prints 75.75 km, which is d√(5.74e9), twice his own Eq. 8),
  `psfCoreRadiusM`.
- `lens`, the Sun's corona (Turyshev & Andersson 2003, MNRAS 341, 577, Eq. 15–16): `solarPlasmaCriticalHz`
  (121.9 GHz at the limb; the paper rounds to 120), `solarPlasmaFocusM`, `solarPlasmaNearestFocusM`. Below
  the critical frequency the plasma cancels the deflection; at the hydrogen line the Sun focuses no nearer
  than 3.820e4 AU (0.604 ly), at 10 GHz 3,388 AU, at 1 THz 556 AU.
- `lens`, `lensedLookSnr`: a whole-planet spectrum on the focal line, from Turyshev et al. 2018
  (arXiv:1803.04319: SNR 10³ in 1 s for a 1 m telescope and an Earth twin at 30 pc), scaled as the
  planet's flux, 1/D², d^(3/2), and (an assumption, labelled) the lens's gain with the Sun's corona.
- `beacon` (new): a beacon working through a target list (Benford, Benford & Benford 2010, Astrobiology 10,
  491, Eq. 6, §3.1–§3.3): `targetsInSweep` (16F/θ²), `sweptShareOfList`, `listRevisitS`, `spotDiameterM`,
  `insideBeam`, `expectedVisits`, `certainVisits`, `hearChance` (1 − e^(−(T/τ_r) p)); the registry's beacon
  (`designBeacon...`: 1e17 W, 1 s, 1e-4 rad, F = 1e-4: 160,000 targets, revisited every 1.852 days) and
  `broadbandPulseHz` (the paper's own form, a pulse wider than 1 MHz: 376 ly to the hint, not 11,900).
- `_smoke.ail`: `lensProbe` (VM = interpreter) and the 0.4.0 checks.

## 0.3.2

Fix (stapledons-godot R3-LOOP-LAB §1.3).

- `seti.leakagePresenceRow`: Remnant, Transcended and Ecocide are 0 (were 0.001, 0.005, 0.0005,
  carried from `likelihoodRow`). Leakage is technology in use; the game's truth draws it only for
  a Technological world. With a prior rich in Transcended worlds (the stapledon dial: 0.018
  Transcended against 1.3e-5 Technological) 0.3.1 read a confirmed signal as 77 % Transcended and
  11 % Technological; 0.3.2 reads it as Technological. `beaconPresenceRow` is unchanged (a beacon
  may outlive its builders).

## 0.3.1

Fix (stapledons-godot R3-LOOP-LAB §1.3, the loop kernel's confirmation looks).

- `belief`: a narrowband miss is weighed against the reference search's own threshold, S/N 10
  (new `seti.searchThresholdSnr`, Price et al. 2020), not the hint (SNR 5). With 2.5e11 trials a
  hint is inside the search's noise (OB-152), so a search cannot use it as its threshold, and a
  caller that records hits at 10 must weigh misses at 10. A candidate not seen again where the
  re-look would have reached SNR 10 now halves (OB-165: 0.05454 from a 1 in 24,000 prior; 0.3.0
  gave 3.307e-8); where it would have reached 20 it falls to 8.792e-25 (new OB-167). OB-166 is
  now a miss at reachable SNR 5 against 10 (0.9999997). Detections are weighed as in 0.3.0.
- `belief.observationLikelihood`: a narrowband miss's P(look | there) was Q(thr - y), the chance
  of a detection; it is now Q(y - thr), the chance of a miss. `posterior` was not affected (it
  reads `seti.lookTerm`, which had it right).

## 0.3.0

Breaking (minor bump on 0.x; stapledons-godot R3-LOOP-LAB, "hearing and believing", ledger
D-187: the loop's physics follows the literature). Two new modules, and `posterior` weighs the
two narrowband radio signals differently: the same observations of `Beacon` or `Leakage` now give
different beliefs. Nothing is removed; every other signal is weighed exactly as before.

- `ladder` (new): stapledons-design `physics/observation.md` §2.12, rows OB-119..OB-150. How long
  a transmitter's beam stays on a receiver and how often it returns: `gainFromDb`,
  `apertureGain`, `eirpOfW`, `beamFraction` (f_b = P/EIRP), `rotationRadS`, `dwellUntrackedS`,
  `dwellTrackedS`, `longestTrackS`, `onSignalS` (t_on = eta_tx min(dwell, track)), `codedReachM`
  (a coded transmission's reach), `bandSkyShare`, `litShare` (f_tx f_b / f_sky),
  `expectedCrossings` (p T / t_on), `meanWaitS`, `beaconDwellOverRevisit` and `beaconRevisitS`
  (Benford et al. 2010, Eq. 6); and the registry's reference radar (Arecibo 1997-2020):
  `typicalRadarOnS()` (217.6 s on signal for a tracked asteroid, OB-127) and
  `areciboRandomLitShare()` (OB-150 per 30 days: 6.795e-6 crossings).
- `seti` (new): what a narrowband detection is worth. `gaussTail` and `logGaussTail` (the unit
  normal's tail, log form); `searchTrials` (channels x drift steps);
  `thermalFalseAlarm` (1 - exp(-N Q(x))); `falseAlarm` (noise or a false signal of interest);
  `detectionProb`; the reference search, Breakthrough Listen's GBT L band (`referenceTrials`,
  2.469e11); `soiRatePerLook` = 1 / 2,769, the one false signal of interest (blc1, Sheikh et
  al. 2021) in Breakthrough Listen's nearby-star target observations (Enriquez et al. 2017,
  Price et al. 2020, Smith et al. 2021); `referenceWindowFraction` = 4 kHz / 800 MHz, the blc1
  re-observation window; `leakagePresenceRow` and `beaconPresenceRow` (0 for every world without
  technology: nothing natural is that narrow, Tarter 2001); `narrowbandLogLr` and `presenceMix`.
  Check values: proposed rows OB-151..OB-166 (stapledons-design PR).
- `belief`: `posterior`, `observationLikelihood` and `pLifeCeiling` read `Beacon` and `Leakage`
  through `seti` and the new `presence(signal, host, state)` instead of `confidence` and its 0.999
  cap. A first detection at SNR 10 is worth a likelihood ratio of 2,769 (the interference rate);
  a hint (SNR 5) is worth nothing (noise crosses SNR 5 somewhere in the search); a confirmation in
  the first one's window is worth 1.5e12, so minds go from 1 in 24,000 to 0.10 on a candidate and
  to 1 - 1.6e-8 on a confirmed signal; a candidate not seen again where it would have been falls
  below its prior. New exports `isNarrowband` and `presence`. `likelihood` and `likelihoodRow`
  keep their 0.2 values for both signals (the contract holds), and `lifeOddsGainBound` still
  reports the table's ratio for them, which `posterior` no longer obeys (no sterile world shows a
  narrowband signal, so there is no finite bound).
- Tests: `ladder_test.ail` (OB-119..OB-150), `seti_test.ail` (OB-151..OB-166, the tail against
  its known values, order independence, no underflow, a prior with no technology stays without);
  `belief_test.ail`'s cap and underflow cases moved from Leakage and Beacon to NightLights and
  IndustrialGas.

## 0.2.2

Fix: builds on AILANG 1.0. 0.2.1 depended on `sunholo/relativity` 0.14.0, which
imports `nth_or`, a pre-1.0 alias that AILANG v0.64.0 removed, so 0.2.1 failed
to load on v0.64+ and 1.0. It now depends on `sunholo/relativity` 0.14.1, and the
`ailang` floor rises from `>=0.54.18` to `>=0.64.0`. Consumers on AILANG v0.56.x stay on
0.2.1, which is still dual-compatible there. No API or physics change.

## 0.2.1

Patch dependency bump: raise transitive `sunholo/relativity` dependency pin from `0.12.0` to
`0.14.0` so downstream packages (such as `stapledons-godot` R2-KERR) can depend on
`sunholo/relativity` `0.14.0` without a transitive version conflict. No API or physics changes
in `sunholo/observe`.

## 0.2.0

Feature (minor bump; stapledons-godot R3-REASONS RT1a and RT1b). Five new modules, nothing
removed or changed in `lightcone`. The photon, link and waste-heat modules implement
stapledons-design `physics/observation.md` (baseline-2026.11) §2 and reproduce its rows
OB-1..OB-52 at the printed significant figures. They work in SI, with the unit in every parameter
name; `lightcone` still works at c = 1 in light-years. No new dependency.

- `constants`: h, c, k, AU, parsec, Julian light-year, jansky, arcsecond and milliarcsecond, the
  nominal solar, Earth and Jupiter values (IAU 2015 B3), hc/k, and the two detection thresholds
  `snrHint` (5) and `snrStrong` (10).
- `photon`: `planckPhotonRadiance(tempK, band)`, the blackbody photon integral over a top-hat band
  by the registry's exact series (relative 1e-6 against Simpson's rule for band edge × T ≤ 0.7 m K);
  `photonFlux`, `photonRate(src, distanceM, apertureM, band, throughput)`; `lambertPhase` and
  `planetContrast(geomAlbedo, planetRadiusM, orbitM, phaseRad)`; `magFactor`, `noiseFloorContrast`;
  `diffractionRad`, `innerWorkingAngleRad`, `separationRad`, `iwaLimitDistanceM`, `observable`;
  the background terms `photometricApertureArcsec2`, `zeroMagRate`, `zodiRate` (one term: local
  zodi or exozodi), `zodiTotalRate`, `residualStarRate`, `backgroundRate`, `darkRate`; `snr` and
  `timeToSnrS`; `planetBudget`, which returns the signal, background and dark rates for a planet
  beside a blackbody star; and the registry's `referenceInstrument`, `referenceZodi`, `noZodi`,
  `sunBlackbody`.
- `link`: `dishAreaM2`, `sefdWm2Hz`, `sefdJy`, `fluxWm2`, `linkSnr(eirpW, distanceM, areaM2,
  bandwidthHz, tSysK)` (the SNR in one channel after one coherence time, OB-30), `linkSnrSefd`,
  `integratedSnr` (the radiometer equation), the reach inversions `reachM` and `reachSefdM`,
  `eirpFromErpW`, and the registry's receivers `referenceDishAreaM2`, `referenceTsysK`,
  `largeArrayAreaM2`.
- `wasteheat`: `wasteHeatFactor` (K(λ), Wright et al. 2014), `wasteHeatExcess`,
  `wasteHeatFractionFor`.
- `belief`: **a game model, not registry physics; every number is a design value awaiting
  review.** `likelihoodRow(signal, host)` is the one table: the chance that a world in each of
  the eight planet states shows each of ten signals, for FGK and M hosts, with the false
  positives of stapledons-design signals-and-instruments §4.2–§4.3 (abiotic O₂ on M-dwarf worlds,
  mineral edges, glint without life, natural infrared excess). `likelihood(signal, host, state)`
  reads it. `confidence(snr)` = 1 − 2^−(snr/5)², capped at 0.999: 1/2 at a hint, 15/16 at strong.
  `posterior(prior, host, observations)` is Bayes over the eight states and returns the belief,
  the index of the observation that alone moves the prior furthest, and how far. Looks at one
  signal are combined before the table is applied, so repeats saturate; a non-detection counts
  by the SNR it could have reached; the result is the same bits for any order of observations.
  `pLifeCeiling` and `lifeOddsGainBound` state the bound on a false positive (O₂ alone around an
  M dwarf multiplies the odds of life against a sterile world by at most 4.5). The states are
  `sunholo/worlds` `PlanetState`'s by name and order, as a local type: map by `stateIndex`.
- Tests: `photon_test.ail` (OB-1..OB-27, OB-41..OB-50, the series against Simpson's rule),
  `link_test.ail` (OB-28..OB-37, OB-51, OB-52), `wasteheat_test.ail` (OB-38..OB-40),
  `belief_test.ail` (normalisation, the prior-only case, the false-positive bound, quiet worlds,
  order independence, 250 looks without underflow), `constants_test.ail` (every constant bit for
  bit). 130 tests, the same on the strict bytecode VM and the interpreter.
  `_smoke.ail` gains `budgetProbe` and `beliefProbe`, byte-identical on both.
- `posterior` sums each signal's looks as log-odds and never forms their product, so no number of
  looks underflows; the factor dropped is the same for every state and cancels on normalising.
- Domains that hold in float64, not only over the reals: `bandOf` needs a width of at least 1e-13
  of the centre (`narrowBandOk`), `resolutionElement` R ≤ 1e12, and `wasteHeatFractionFor` an
  excess of at most `maxExcessRatio()` (1e12) × K.
- Contracts are checked only under `--verify-contracts`; AGENT.md lists the inputs a caller must
  validate.
- Contracts state the physical domains (positive distances and apertures, throughput in [0, 1],
  B t ≥ 1) and hold at run time over the probes (`--verify-contracts`). They are runtime
  assertions for the transcendental formulas, not SMT proofs. Known verifier issue on AILANG
  v0.56.1: float division is encoded as integer division, so eight division-only functions
  report a verifier error and `photon.bandOf` reports a false counterexample
  (width 1/2: 0.5 / 2.0 is taken as 0), which `pkg quality` counts as PUB006. Reported as
  ailang#2277; the contract is true, holds at run time, and is kept as written (resolved on
  AILANG v1.0.0-rc.5, where `pkg quality` and `publish` pass with 0 refuted).
- Dual-version compatibility: `belief` uses a local `nthFloat` helper instead of `std/list.nthOr`
  / `nth_or`, so `0.2.0` builds and passes tests on both AILANG `v0.56.1` (`>=0.54.18`) and
  `v1.0.0-rc.5+`.

## 0.1.0

Feature (new package; stapledons-godot R3-EARTH-LINK EL1, stapledons-design
physics/relativity-spec.md RS-26..RS-37, the "Light cone and Earth's link" row). Pure float64,
c = 1, light-years and years in the galaxy frame, home (Sol) at the origin. Depends on
sunholo/relativity 0.12.0 for the Doppler factor; no formula from relativity is repeated here.

- `lightcone.seenAt(t, obs, src)`: t − |obs − src|, the emission time of light from a static source.
- `lightcone.catchUp(delta, oneMinusBeta)`: delta / (1 − β), when a signal sent delta after
  departure reaches a ship on a straight outbound cruise. 1 − β comes from the caller
  (`kinematics.oneMinusBeta`).
- `lightcone.triangleExcess(a, b)`: |a| + |b| − |b − a|, clamped at 0 against rounding.
- `lightcone.onBeamLine(port, p, angTol)`: p on the ray from home through `port`, by
  atan2(|p × port|, p · port) ≤ angTol with p · port > 0 (home and the far side excluded).
- `lightcone.linkWindow(a, b, legT, covered)`: 0 if covered, else max(0, |a| + |b| − legT).
- `lightcone.earthRate(pos, heading, phi)`: γ(1 + β cos θ) for home's direction through
  `optics.gammaOnePlusBetaCos`, the cosine clamped to [−1, 1]; −heading at home (|pos| < 1e-12 ly).
- `sub`, `cross`, `atSolLy`.
- Tests: `lightcone_test.ail`, RS-26..RS-37 against closed forms (rates to 1e-9 relative, written
  from 1 − β so β = 0.999999 is exact), the at-home guard, onBeamLine's 1e-8 rad resolution and the
  α Cen news epoch 0.043984 (stapledons-godot M4.4 AC1).
