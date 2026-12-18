# sunholo/crew_core

Pure, deterministic captain/crew host and population-cohort simulation in AILANG, built on `sunholo/social_dynamics` (`0.5.0`). All public exports are pure; the `IO` effect ceiling is used only by the private `_smoke.ail` entrypoint.

## Dependency

In `ailang.toml`:

```toml
[dependencies]
"sunholo/crew_core" = "0.8.0"
```

`sunholo/crew_core` 0.8.0 depends on `sunholo/social_dynamics` 0.5.0 (path form `../social-dynamics` during development until `social_dynamics` 0.5.0 is published; registry form `"0.5.0"` at release).

## Cohort influence networks (`cohorts`, 0.8.0)

`driftWith` adds pure, fail-closed cross-cohort trust influence using `sunholo/social_dynamics/influence` (`coupled` and `settle`), while keeping `drift`, mood drift, `yearsTo`, and `yearsToTrusting` unchanged bit for bit.

```ailang
import std/result (Result, Ok, Err)
import pkg/sunholo/crew_core/cohorts (
  Population, Signal, NetError,
  contactNet, noInfluence, trustTargets, driftWith
)

export pure func stepWeek(p: Population, day: int, signals: [Signal], short: [string]) -> Result[Population, NetError] = {
  -- Rebuild contactNet(p) on each call so generation splits never leave a stale net.
  let net = contactNet(p);
  driftWith(p, day, signals, short, net)
}

export pure func previewTargets(p: Population, signals: [Signal], short: [string]) -> Result[[int], NetError] =
  trustTargets(p, signals, short, contactNet(p))
```

Key guarantees:
- **Fail closed:** bad network shape, duplicate cohort ids (in the population or network), missing/unknown cohorts, bad row lengths, non-stochastic rows, or self weights below `200,000` ppm return `Err(NetError)` without drifting anything.
- **Children listen, never speak:** `contactNet(p)` gives adults `0` weight on `children`, while `children` listen to adults by headcount.
- **Bounded influence:** with Design weights (`contactSelfPpm() = 600000`), cross-cohort influence shifts a target by at most one band.
- **Additive identity:** `driftWith(p, day, signals, short, noInfluence(p)) == Ok(drift(p, day, signals, short))` on every unique-id population.

See [AGENT.md](AGENT.md) and [CHANGELOG.md](CHANGELOG.md) for scenario schemas, session driving, stand-downs, and full release history.
