# sunholo/biosphere

Model a fictional biosphere from its star, orbit and planetary conditions. The
exports are pure. The package allows `IO` for the smoke test only.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/biosphere" = { path = "../packages/biosphere" }
```

Estimate the wavelength of peak surface photon flux in nanometres for a star at
5770 K. The model returns 677 nm.

```ailang
module example

import pkg/sunholo/biosphere/physics (peakPhotonNm)

export pure func main() -> float = peakPhotonNm(5770.0)
```

The `physics` module estimates light, gravity and tidal locking. In `traits`,
pass world inputs and reproducible random draws to `drawBiosphere`. Use
`traitTable` to see which traits are labelled known or speculative.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
