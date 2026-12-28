# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/text_metrics`:
- Pure Unicode-aware edit distances (`levenshtein`, `normalizedLevenshtein`, `damerauLevenshtein` OSA, `hamming`).
- Pure similarity metrics (`jaro`, `jaroWinkler`, `jaroWinklerWith`, `ngramJaccard`, `diceCoefficient`).
- Deterministic fuzzy ranking (`fuzzyRank`, `fuzzyTopK`).
- Frozen Python 3 oracle tests, metric axiom properties (identity, symmetry, triangle inequality), and pure `_smoke.ail`.
