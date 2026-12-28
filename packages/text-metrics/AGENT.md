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
- `jaroWinkler(a: string, b: string) -> float` (`prefixScale = 0.1`, max prefix 4)
- `jaroWinklerWith(a: string, b: string, prefixScale: float) -> float` (`0.0 <= prefixScale <= 0.25`)
- `ngramJaccard(a: string, b: string, n: int) -> float`
- `diceCoefficient(a: string, b: string, n: int) -> float`
- `fuzzyRank(query: string, candidates: [string]) -> [(string, float)]`
- `fuzzyTopK(query: string, candidates: [string], k: int) -> [(string, float)]`

## Validation
All oracle vectors match Python 3 reference implementations within `1e-12`.
```bash
ailang check --package .
ailang check --strict-bytecode metrics.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Fuzzy ranking and string-metric APIs are inspired by **RapidFuzz**, **Python `difflib.SequenceMatcher`**, and **R stringdist**. Metrics implement **Levenshtein (1966)** edit distance, **Optimal String Alignment** (restricted Damerau-Levenshtein distance), **Jaro (1989) / Winkler (1990)** similarity, **Jaccard (1901)** n-gram similarity, and the **Sørensen-Dice** coefficient.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
