# sunholo/special_math

Evaluate special functions for probability calculations and numerical
analysis, including normal quantiles and incomplete gamma functions.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/special_math" = { path = "../ailang-packages/packages/special-math" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/math (absFloat)
import pkg/sunholo/special_math/normal (normalInvCdf, normalCdf)

test "find the upper cutoff of a central 95 percent normal interval" {
  let z = normalInvCdf(0.975);
  absFloat(z - 1.959964) < 1e-6 && absFloat(normalCdf(z) - 0.975) < 1e-12
}
```

Use `normal` to convert between standard normal scores and probabilities,
`gamma` for beta functions and log factorials, and `incomplete` for
`incBeta`, `incGammaP` and `incGammaQ`. The `bessel` module provides
`besselJ0` and `besselJ1`.

See [AGENT.md](AGENT.md) for the full guide.
