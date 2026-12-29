# Changelog

## 0.2.1

- `AGENT.md` says that `jaroWinkler` always adds the prefix bonus. No behaviour change.

## 0.2.0

- `jaro` has new code, in the new module `sunholo/text_metrics/jaro`: ported from RapidFuzz 4.0.1 (MIT), with
  its notice in `AGENT.md`. The function in `metrics` passes the call through, so imports stay the same.
- **Some results change.** As in RapidFuzz, half the number of transposed characters is now rounded down.
  Where that number is odd, `jaro`, `jaroWinkler` and the fuzzy ranking give higher values:
  `jaro("saturday", "sunday")` is 0.7528, before 0.7194.
- `jaro_test.ail` holds results printed by RapidFuzz; `tools/compare_rapidfuzz.py` in the repository compares more.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate.

## 0.1.0

Initial release of `sunholo/text_metrics`:
- Pure Unicode-aware edit distances (`levenshtein`, `normalizedLevenshtein`, `damerauLevenshtein` OSA, `hamming`).
- Pure similarity metrics (`jaro`, `jaroWinkler`, `jaroWinklerWith`, `ngramJaccard`, `diceCoefficient`).
- Deterministic fuzzy ranking (`fuzzyRank`, `fuzzyTopK`).
- Frozen Python 3 oracle tests, metric axiom properties (identity, symmetry, triangle inequality), and pure `_smoke.ail`.
