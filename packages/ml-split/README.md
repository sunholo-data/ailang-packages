# sunholo/ml_split

Create reproducible training and test splits from row indices. All functions are
pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/ml_split" = { path = "../packages/ml-split" }
```

Reserve 30% of ten rows for testing with seed 42. The result is `Some(3)`.

```ailang
module example

import pkg/sunholo/ml_split/split (trainTestSplit)
import std/list (length)
import std/option (Option, Some, None)

export pure func main() -> Option[int] {
  match trainTestSplit(10, 0.3, 42) {
    Some(rows) => Some(length(rows.test)),
    None => None
  }
}
```

Apply the same `train` and `test` indices to features and labels. The `split`
module also supports k-fold and stratified validation, chronological splits and
bootstrap sampling.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
