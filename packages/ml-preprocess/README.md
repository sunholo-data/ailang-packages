# sunholo/ml_preprocess

Prepare features for machine learning and reduce dimensionality with principal
component analysis. All functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/ml_preprocess" = { path = "../packages/ml-preprocess" }
```

Fit a scaler on training values and apply it to a held-out value. A value equal
to the training mean maps to zero.

```ailang
module example

import pkg/sunholo/ml_preprocess/scalers (fitStandard, transformStandard)
import std/array (fromList)
import std/option (Option, Some, None)

export pure func main() -> Option[Array[float]] {
  match fitStandard(fromList([2.0, 4.0, 6.0])) {
    Some(sc) => Some(transformStandard(sc, fromList([4.0]))),
    None => None
  }
}
```

The `scalers` module also supports imputation, one-hot encoding and robust
scaling. In `pca`, use `pcaFitTransform` on training rows and reuse the fit with
`pcaTransform` on new rows.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
