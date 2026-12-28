# sunholo/iter_ext — Agent Guide

Layer 1 pure `itertools` / `more-itertools` / `purrr` helpers over lists plus an explicit pull-iterator `Step[s, a]` ADT (`[effects] max = []`, zero external package dependencies).

## Import Paths

```ailang
import pkg/sunholo/iter_ext/iter (Step, Done, Yield, windows, pairwise, scan, groupRuns, uniqueAdjacent, cartesianProduct, combinations, permutations, repeatN, cycleTake, interleave, zipLongest, chunkBy, flatten1, enumerate, unfold, foldIter, stepRange)
```

## Module Signatures

### `sunholo/iter_ext/iter`

- `type Step[s, a] = Done | Yield(a, s)`
- `windows[a](size: int, xs: [a]) -> [[a]]` — sliding windows (`[]` when `size <= 0` or `size > length(xs)`).
- `pairwise[a](xs: [a]) -> [(a, a)]` — adjacent pairs `(x_i, x_{i+1})`.
- `scan[a, b](f: (b, a) -> b, init: b, xs: [a]) -> [b]` — prefix folds matching Python `itertools.accumulate(..., initial=init)`.
- `groupRuns[a](eq: (a, a) -> bool, xs: [a]) -> [[a]]` — consecutive equal runs (matching `itertools.groupby` for sorted/run input).
- `uniqueAdjacent[a](eq: (a, a) -> bool, xs: [a]) -> [a]` — collapse consecutive duplicates, keeping the first of each run.
- `cartesianProduct[a, b](xs: [a], ys: [b]) -> [(a, b)]` — row-major product matching `itertools.product`.
- `combinations[a](k: int, xs: [a]) -> [[a]]` — lexicographic k-combinations matching `itertools.combinations`.
- `permutations[a](k: int, xs: [a]) -> [[a]]` — lexicographic k-permutations matching `itertools.permutations`.
- `repeatN[a](n: int, x: a) -> [a]` — `n` copies (`[]` when `n <= 0`).
- `cycleTake[a](n: int, xs: [a]) -> [a]` — first `n` elements repeating `xs` cyclically (`[]` when `n <= 0` or `xs == []`).
- `interleave[a](xs: [a], ys: [a]) -> [a]` — alternates elements and appends any remaining tail.
- `zipLongest[a, b](xs: [a], ys: [b]) -> [(Option[a], Option[b])]` — matches `itertools.zip_longest(..., fillvalue=None)`.
- `chunkBy[a](size: int, xs: [a]) -> [[a]]` — contiguous chunks of length up to `size` (`[]` when `size <= 0`).
- `flatten1[a](xss: [[a]]) -> [a]` — single-level flatten (O(n) total length).
- `enumerate[a](xs: [a]) -> [(int, a)]` — 0-based indexed pairs.
- `unfold[s, a](step: s -> Step[s, a], seed: s, maxSteps: int) -> [a]` — bounded pull-iterator drain.
- `foldIter[s, a, b](step: s -> Step[s, a], seed: s, maxSteps: int, f: (b, a) -> b, acc: b) -> b` — bounded pull-iterator fold without intermediate list allocation.
- `stepRange(cur: int, stop: int, by: int) -> Step[int, int]` — step helper for ascending/descending integer ranges (`Done` when `by == 0` or past `stop`).

## Notes

- All list-building functions use reverse+cons accumulators (avoiding quadratic `++`).
- Explicit `eq: (a, a -> bool)` avoids requiring `Eq[a]` on `groupRuns` and `uniqueAdjacent`.
- Polymorphic contracts are checked at runtime; Z3 skips polymorphic type variables (`PUB016`).

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode iter.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | pairwise, combinations, permutations, product and zip_longest behaviour and order | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |
| [more-itertools](https://github.com/more-itertools/more-itertools) 11.2.1 | interface modelled on | windows, chunks and interleave | Erik Rose and contributors | [MIT](https://github.com/more-itertools/more-itertools/blob/v11.2.1/LICENSE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | pairwise, scan, groupRuns, cartesianProduct, combinations, permutations, zipLongest and cycleTake examples | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Expected values in the tests: Python 3.14.5 `itertools`, which was run for the main cases; the rest are written by hand.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/iter-ext) holds the same list for programs.
