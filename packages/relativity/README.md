# sunholo/relativity

Pure special- and general-relativity maths for AILANG: trip times and
phase-by-phase trip plans, exact relativistic motion, Higgs-bubble energetics
(photon drive, interstellar-medium drag and glow, forward CMB), what a fast observer sees (aberration, Doppler colour and
brightness), Schwarzschild black holes (closed forms for shadow, clocks, orbits,
tides and hover, and exact null geodesics: lens map, images, Einstein rings).

```sh
ailang install sunholo/relativity
ailang pkg-docs sunholo/relativity   # AGENT.md: usage, units, pitfalls
```

It was built as the physics core of the Stapledon's Voyage rebuild, where the
visuals have to be physically right. It is general-purpose and has no effects.

`photometry` converts Gaia BP-RP or Johnson B-V dwarf colours to temperature, Gaia G to Johnson V, magnitudes to lux and surface brightness to cd/m², gives the naked-eye point-source threshold against a background (Crumey 2014), and (0.11.0) a star's radius from V, distance and Teff: `bolometricCorrectionV` (Pecaut & Mamajek BCv), `luminositySunFromV`, `radiusSunFromLuminosity` (within a few percent for FGK stars and K giants, about 30% for M dwarfs). `blackbody.photopicRadiance` is a blackbody's absolute luminance in cd/m², `optics.cmbSeenTemperature` the CMB temperature seen in any direction at any speed, and `optics.apparentDisc` the apparent centre and size of a nearby sphere (a planet on a fast pass).

`blackbody_photometry` approximates white dwarfs as blackbodies: Gaia BP-RP to temperature (about 4% hot, 10% band) and to Johnson V (about 0.1 mag).

`journey` plans boost-cruise-brake and flip-and-burn trips with their phase boundaries (`planBurnCoastBurn`, `planFlipAndBurn`, `phaseAt`, `motionAt`), optionally ending in a gentler final approach (`planBurnCoastBrakeApproach`, `inApproach`), and solves a leg for a boost and cruise duration (`rapidityForTimedLeg`, `rapidityForTimedApproach`). `medium` gives the Higgs-bubble energetics in SI: photon-drive energy, elastic-mirror ISM drag, load, glow (mean, angular profile `glowEmittanceAt`, and the blackbody spectrum `glowTemperatureAt`, `glowRadianceAt`, `glowEfficacyAt`, `glowLuminanceAt`), the trip energy ledger and the power to hover against gravity (`hoverPower`); from 0.12.0 also the mass-equivalent density of a dusty medium, drag energy by column and the drive-hold limit (`massEquivalentDensity`, `columnDragEnergy`, `tripEnergyColumn`, `driveHoldMaxPhi`). `dust` (0.12.0) gives dust-grain impacts on the wall: kinetic energy, swept counts and rates per ship second, and the wall afterglow (a labelled game approximation: temperature, emittance, luminance, and the smallest grain visible against a background). `bubble` (0.15.0) adds SI Higgs-bubble landing, buoyancy and strike arithmetic: displaced volume, neutral-buoyancy float density, the exact 7-layer US Standard Atmosphere 1976 density and float altitude (0–86 km geometric), isothermal float altitude for alien atmospheres, neutral-buoyancy bob period, C_d = 2 terminal speed and wind force, flat-ground crush radius, relativistic strike energy (`2 sinh^2(phi/2) m c^2`), momentum (`m c sinh phi`), one-way boost mass (`F / phi`), atmospheric stopping column (`stopColumn`), mean inward strike-glow fluence (`strikeGlowFluence`), gravity-drop energy (`gravityDropEnergy`), and uniform-sphere binding and thermal vaporization comparisons.
