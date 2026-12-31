# sunholo/text_metrics

Measure differences between Unicode strings and rank fuzzy matches.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/text_metrics" = { path = "../ailang-packages/packages/text-metrics" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/text_metrics/metrics (levenshtein, damerauLevenshtein)

test "count an adjacent swap as one edit" {
  levenshtein("form", "from") == 2 &&
  damerauLevenshtein("form", "from") == 1
}
```

Use `metrics.fuzzyRank` to order candidates or `metrics.fuzzyTopK` to
limit the result count. The same module provides `jaro` and `jaroWinkler`
similarity scores.

See [AGENT.md](AGENT.md) for the full guide.
