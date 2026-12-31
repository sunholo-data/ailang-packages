# sunholo/optimize

Find roots of scalar functions or minimize objectives with one or more
variables.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/optimize" = { path = "../ailang-packages/packages/optimize" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/math (absFloat)
import pkg/sunholo/optimize/config (defaultOptConfig)
import pkg/sunholo/optimize/opt1d (bisect)

pure func residual(x: float) -> float = x * x - 2.0

test "find the positive square root of two" {
  let cfg = { defaultOptConfig() | tol: 1e-10 };
  let root = bisect(residual, 1.0, 2.0, cfg);
  root.converged && absFloat(residual(root.x)) < 1e-8
}
```

For `opt1d` bisection, choose endpoints where the continuous function
has opposite signs. Check `converged` before using the estimate. The
`config` module defines tolerances and stopping criteria, `brent` offers
`brentRoot` and `brentMin`, and `multivar` includes `nelderMead` and `bfgs`.

See [AGENT.md](AGENT.md) for the full guide.
