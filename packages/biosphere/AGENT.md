# sunholo/biosphere

## When to use

To give a living world a biosphere that follows from its physics: what its life runs on,
what colour it is under its star, how big and how airborne it can get, whether its world is
tidally locked, and, for minds, how they signal and write. Pure and deterministic. The
caller keys the uniforms (18) from the world, so the same world always gets the same
biosphere; this package has no RNG and no I/O.

## Modules

- `sunholo/biosphere/physics`: the physical rules and their check values (luminosity, Kiang peak
  photon flux and PAR photons, gravity, air density, Kepler, tidal despin time, water shares,
  land and flight limits).
- `sunholo/biosphere/traits`: `WorldInput`, `Biosphere`, `Minds`, `drawBiosphere`, `buckets`,
  `contentKey`, `traitTable`, `starClassOf`, and the design thresholds.

## Inputs

`WorldInput { teffK, rStarSun, mStarSun, ageGyr, aAu, radiusEarth, massEarth, stage }`.
`stage` is `microbial`, `complex`, `minds` (minds now), `minds-ended` (minds that ended or
left) or `ecocide`. `ageGyr` decides tidal locking. Units: K, suns, Gyr, AU, Earth units.

## Labels

`traitTable(b)` gives every trait as `{key, value, label, source}`. **Known**: physics or
Earth's record (insolation, gravity, air density, Kiang's peak photon flux and PAR photons,
the square-cube land limit, carbon-and-water as the only chemistry known). **Speculation**: a
design value, stated as such; where it follows a paper the source names it (water classes
after Tian & Ida 2015, pigments after Kiang et al. 2007, the eyeball state after
Pierrehumbert 2011). Every literature value was checked against the paper (physics.ail's
header lists them).

## Buckets

`buckets(b)` gives ten closed fields (star class, stage, energy, colour, realm, biome, body,
flight, signal mode, script) and `contentKey(b)` joins them with `|`: a picture generated for
one key serves every world with the same key.

## Check values

`physics_test.ail` and `traits_test.ail`; `_smoke.ail` (`main` prints OK; `probe` prints four
check worlds' traits, byte-identical on the strict VM and the interpreter).
