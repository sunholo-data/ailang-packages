# Changelog

## 0.1.1

Eyes follow the star's own light. 0.1.0 put an eye's peak at the surface peak photon flux,
which on Earth is about 677 nm, while the human eye peaks at 555 nm. The eye now sits at the
human eye's ratio to its star's Wien peak (555.17 nm in vacuum, the candela's 540 THz, over the
Sun's 502 nm; design, anchored to Earth): `physics.wienPeakNm`, `physics.humanPhotopicPeakNm`,
`traits.visionPeakNm`. The `vision` trait and `visionNm` change; the content key does not (vision
is not a bucket). Every other trait is unchanged for the same inputs.

## 0.1.0

First release: seeded biospheres for living worlds (Stapledon's Voyage ledger D-194).

- `physics`: Stefan-Boltzmann luminosity; Kiang et al. 2007 Table 2a surface peak
  photon-flux wavelength and PAR 400-700 / 400-1100 nm photon fluxes relative to Earth,
  interpolated in Teff (F2V 450.9 nm, G2V 677.0, K2V 667.2, M1V 753.9, M5V 1043.2; the middle
  of each column's reported range; F2V, G2V, K2V Teff from Pecaut & Mamajek 2013, version
  2022.04.16); the Lingam & Loeb 2019 0.2 solar-mass visible-light limit; surface gravity;
  ideal-gas air density; Kepler's third law; the Barnes 2017 constant-phase-lag despin time
  (k2 0.3, Earth's inertia factor 0.3307; an Earth from a 3-day spin at Q 12 locks in 6.6 Gyr,
  Barnes reports about 4.5 Gyr from his full runs); Tian & Ida 2015 ocean / dune / Earth-like
  water shares at 0.3, 0.5 and 1.0 solar masses; the square-cube land limit from
  Argentinosaurus (83,230 kg, Sellers et al. 2013) and an induced-power flight limit
  rho^3 / g^9 from the largest pterosaurs (250 kg, Witton & Habib 2010).
- `traits`: `drawBiosphere(world, uniforms)` (18 uniforms, keyed by the caller; a missing one
  reads 0.5): climate, air, water class and ocean fraction, realm, tidal lock (either tide
  model, even odds), biome (terminator, eyeball substellar sea after Pierrehumbert 2011,
  under-ice, oases, poles, global), chemistry, chirality, energy (oxygenic, oxygenic into
  the near-infrared, anoxygenic near-infrared, chemosynthetic after Corliss et al. 1979),
  pigment peak (Kiang's rule) and red edge, colour as a human would see it, body plan,
  largest size, flight, vision and, for minds, sociality, signal mode, rhythm, face,
  expression, glyph script and carrier. `buckets` and `contentKey` (ten closed fields) for
  content-addressed pictures; `traitTable` labels every trait Known or Speculation with
  its source.
