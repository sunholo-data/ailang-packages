# sunholo/timeseries

Compute rolling statistics, resample time-stamped data and align observations.
All functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/timeseries" = { path = "../packages/timeseries" }
```

Average consecutive pairs. The first position has no complete window, so the
result starts with `None`, followed by `Some(3.0)` and `Some(6.0)`.

```ailang
module example

import pkg/sunholo/timeseries/series (rollMean)
import std/array (fromList)
import std/option (Option)

export pure func main() -> Array[Option[float]] =
  rollMean(fromList([2.0, 4.0, 8.0]), 2)
```

Use `series` for operations by position, including lags, differences and
autocorrelation. Use `timed` for fixed time buckets and joins on millisecond
timestamps (`alignInner` and `alignAsOf`).

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
