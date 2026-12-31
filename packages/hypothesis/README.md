# sunholo/hypothesis

Test hypotheses, adjust for multiple comparisons and estimate bootstrap
confidence intervals. All functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/hypothesis" = { path = "../packages/hypothesis" }
```

Test whether the sample mean differs from 3.0. Here the sample mean equals the
null value, so the two-sided p-value is 1.0.

```ailang
module example

import pkg/sunholo/hypothesis/types (TwoSided)
import pkg/sunholo/hypothesis/parametric (oneSampleTTest)
import std/array (fromList)
import std/result (Result, Ok, Err)

export pure func main() -> Result[float, string] {
  match oneSampleTTest(fromList([2.0, 3.0, 4.0]), 3.0, TwoSided) {
    Ok(testResult) => Ok(testResult.pValue),
    Err(reason) => Err(reason)
  }
}
```

Use `types` to select the alternative, `parametric` for t-tests and ANOVA, and
`nonparam` for rank and goodness-of-fit tests. `kolmogorov` supplies
the survival function for the Kolmogorov distribution. `adjust` includes Bonferroni and
Benjamini–Hochberg corrections.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
