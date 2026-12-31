# sunholo/stats_desc

Summarize numerical samples and measure correlation between paired observations.
All functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/stats_desc" = { path = "../packages/stats-desc" }
```

Find the median of an unsorted list. The result is `Some(4.0)`.

```ailang
module example

import pkg/sunholo/stats_desc/lists (medianList)
import std/option (Option)

export pure func main() -> Option[float] = medianList([9.0, 2.0, 4.0])
```

Use `lists` for ordinary lists. For arrays, `summary` provides moments,
quantiles and histograms, while `corr` provides covariance and Pearson, Spearman
and Kendall correlations. An empty list has no median and returns `None`.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
