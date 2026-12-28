# Changelog

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 `statistics` for rolling values; otherwise formulas the writing agent coded itself in plain Python, not the credited programs.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/timeseries`:
- Array series primitives (`sunholo/timeseries/series`): `lag`, `lead`, `diff`, `pctChange`, `cumsum`, `expandingMean`, `ewma` (`adjust=False`), `rollSum`, `rollMean`, `rollMin`, `rollMax`, `rollStd` (sample `ddof=1`, compensated two-pass variance), and `autocorr` (full-series biased ACF).
- Timestamped series primitives (`sunholo/timeseries/timed`): `TimedPoint`, `AlignedPair`, `bucketStart` (Euclidean floor division for negative timestamps), `isSortedByTs`, `resampleMean`, `resampleLast`, `alignInner`, and `alignAsOf` (forward-fill as-of join).
- Frozen Python 3 oracle tests and algebraic property tests (telescoping sums, large-offset rolling std accuracy, EWMA edge cases, negative timestamp bucketing, as-of join invariants).
