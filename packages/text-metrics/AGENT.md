# sunholo/text_metrics

## When to use this package
Pure Unicode-aware string distance, similarity, and deterministic fuzzy matching (`[effects] max = []`, 0 external dependencies).

## Quick start
```ailang
import pkg/sunholo/text_metrics/metrics (
  levenshtein, normalizedLevenshtein, damerauLevenshtein,
  hamming, jaro, jaroWinkler, ngramJaccard, diceCoefficient,
  fuzzyRank, fuzzyTopK
)

let d = levenshtein("kitten", "sitting");         -- 3
let s = jaroWinkler("martha", "marhta");          -- 0.961111111111111
let top = fuzzyTopK("martha", ["zebra", "marhta", "martha"], 2);
```

## Exported functions (`sunholo/text_metrics/metrics`)
- `levenshtein(a: string, b: string) -> int`
- `normalizedLevenshtein(a: string, b: string) -> float` (`[0.0, 1.0]`)
- `damerauLevenshtein(a: string, b: string) -> int` (Optimal String Alignment / restricted DL)
- `hamming(a: string, b: string) -> Option[int]` (`None` on length mismatch)
- `jaro(a: string, b: string) -> float` (`[0.0, 1.0]`)
- `jaroWinkler(a: string, b: string) -> float` (`prefixScale = 0.1`, max prefix 4). The prefix bonus is always added. RapidFuzz and Winkler's own program add it only when the Jaro score is above 0.7, so lower scores differ from theirs.
- `jaroWinklerWith(a: string, b: string, prefixScale: float) -> float` (`0.0 <= prefixScale <= 0.25`)
- `ngramJaccard(a: string, b: string, n: int) -> float`
- `diceCoefficient(a: string, b: string, n: int) -> float`
- `fuzzyRank(query: string, candidates: [string]) -> [(string, float)]`
- `fuzzyTopK(query: string, candidates: [string], k: int) -> [(string, float)]`

## Validation
Expected values come from Python 3 functions written for these tests and agree within `1e-12`.
```bash
ailang check --package .
ailang check --strict-bytecode metrics.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz) 4.0.1 | ported from | Jaro similarity (jaro.ail); choice of metrics and normalised scores | Max Bachmann | [MIT](https://github.com/rapidfuzz/RapidFuzz/blob/v4.0.1/LICENSE) |
| [stringdist (R)](https://cran.r-project.org/package=stringdist) 0.9.17 | interface modelled on | Choice of metrics and normalised scores | Mark van der Loo | [GPL-3.0-only](https://cran.r-project.org/package=stringdist) |

Publications and standards:

- Jaro, M. A. (1989). Advances in Record-Linkage Methodology as Applied to Matching the 1985 Census of Tampa, Florida. Journal of the American Statistical Association 84(406), 414-420. <https://doi.org/10.1080/01621459.1989.10478785> — Jaro similarity.
- Winkler, W. E. (1990). String Comparator Metrics and Enhanced Decision Rules in the Fellegi-Sunter Model of Record Linkage. Proceedings of the Section on Survey Research Methods, American Statistical Association, 354-359. — Prefix adjustment.
- Levenshtein, V. I. (1966). Binary Codes Capable of Correcting Deletions, Insertions, and Reversals. Soviet Physics Doklady 10(8), 707-710. — Edit distance.
- Wagner, R. A. and Fischer, M. J. (1974). The String-to-String Correction Problem. Journal of the ACM 21(1), 168-173. <https://doi.org/10.1145/321796.321811> — Edit-distance table.
- Dice, L. R. (1945). Measures of the Amount of Ecologic Association Between Species. Ecology 26(3), 297-302. <https://doi.org/10.2307/1932409> — Dice coefficient.

Expected values in the tests: formulas the writing agent coded itself in plain Python; for Jaro, RapidFuzz 4.0.1.

AI agents wrote this code. The Jaro function was written from the RapidFuzz source. For the rest, the saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/text-metrics) holds the same list for programs.

## Third-party notices

The package as a whole is under Apache-2.0; `jaro.ail` is a port of `Jaro_py.py` from RapidFuzz 4.0.1, under the licence below.

### RapidFuzz

```text
Copyright (C) 2022 Max Bachmann (Jaro_py.py)

Copyright © 2020-present Max Bachmann
Copyright © 2011 Adam Cohen

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```
