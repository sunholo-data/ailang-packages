# sunholo/iter_ext

Group list items, form combinations, or consume a bounded number of iterator steps. These helpers are pure and require no effects.

```sh
ailang install sunholo/iter_ext@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import pkg/sunholo/iter_ext/iter (windows, chunkBy)

test "compare overlapping windows with separate batches" {
  let xs = [1, 2, 3];
  windows(2, xs) == [[1, 2], [2, 3]] && chunkBy(2, xs) == [[1, 2], [3]]
}
```

The `iter` module includes `pairwise` for adjacent pairs and `groupRuns` for consecutive matches. Use `unfold` to collect iterator values or `foldIter` to accumulate a result.

See [AGENT.md](AGENT.md) for the full API.
