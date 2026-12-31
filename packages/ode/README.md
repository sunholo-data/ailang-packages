# sunholo/ode

Compute definite integrals and solve initial value problems for ordinary
differential equations.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/ode" = { path = "../ailang-packages/packages/ode" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/math (absFloat)
import std/result (Ok)
import pkg/sunholo/ode/quad (simpson)

pure func square(x: float) -> float = x * x

test "integrate x squared from zero to one" {
  match simpson(square, 0.0, 1.0, 10) {
    Ok(area) => absFloat(area - 1.0 / 3.0) < 1e-12,
    _ => false
  }
}
```

In `quad`, `simpson` requires an even subdivision count of at least two.
Use `integrate` in `adaptive` to set a tolerance and depth limit. For ODEs,
`ivp` provides fixed-step `rk4Solve` and adaptive `rk45DormandPrince`.

See [AGENT.md](AGENT.md) for the full guide.
