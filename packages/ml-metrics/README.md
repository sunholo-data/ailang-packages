# sunholo/ml_metrics

Evaluate classification, ranking, regression and clustering results. All
functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/ml_metrics" = { path = "../packages/ml-metrics" }
```

Compute mean absolute error. The two predictions miss by 1 and 2, giving
`Some(1.5)`.

```ailang
module example

import pkg/sunholo/ml_metrics/regression (mae)
import std/array (fromList)
import std/option (Option)

export pure func main() -> Option[float] =
  mae(fromList([3.0, 7.0]), fromList([4.0, 5.0]))
```

Use `regression` for error measures and R², `classification` for confusion
matrices and F-scores, and `ranking` for ROC AUC, precision-recall AUC and log
loss. The `clustering` module compares partitions with `adjustedRandIndex`.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
