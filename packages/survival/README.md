# sunholo/survival

Estimate survival curves from censored observations and compare groups. All
functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/survival" = { path = "../packages/survival" }
```

Find the median survival time. The subject last seen at time 3 is censored, so
the curve first falls below half at time 5.

```ailang
module example

import pkg/sunholo/survival/survival (kaplanMeier)
import std/array (fromList)
import std/option (Option, Some, None)

export pure func main() -> Option[float] {
  let observations = fromList([
    {time: 2.0, event: true},
    {time: 3.0, event: false},
    {time: 5.0, event: true}
  ])
  match kaplanMeier(observations) {
    Some(km) => km.medianSurvival,
    None => None
  }
}
```

The `survival` module also provides `survivalAt` for point estimates,
`logRankTest` for comparing curves and Cox proportional hazards models. A valid
curve can have `None` for its median if survival stays above half.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
