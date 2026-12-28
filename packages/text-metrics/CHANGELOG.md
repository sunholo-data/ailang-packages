# Changelog

## 0.1.0

Initial release of `sunholo/text_metrics`:
- Pure Unicode-aware edit distances (`levenshtein`, `normalizedLevenshtein`, `damerauLevenshtein` OSA, `hamming`).
- Pure similarity metrics (`jaro`, `jaroWinkler`, `jaroWinklerWith`, `ngramJaccard`, `diceCoefficient`).
- Deterministic fuzzy ranking (`fuzzyRank`, `fuzzyTopK`).
- Frozen Python 3 oracle tests, metric axiom properties (identity, symmetry, triangle inequality), and pure `_smoke.ail`.
