# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs. The 105 to 543 example is from Heckbert (1990).
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/scales/scale`: `LinearScale`, `LogScale`, `BandScale`, `ThresholdScale[a]`, with safe `Result`/`Option` constructors and inverses (`linearScale`, `applyLinear`, `invertLinear`, `clampLinear`, `logScale`, `applyLog`, `invertLog`, `bandScale`, `bandStep`, `bandwidth`, `applyBand`, `thresholdScale`, `thresholdIndex`, `applyThreshold`).
- `sunholo/scales/ticks`: Heckbert (1990) nice axis numbers (`niceNum`, `niceDomain`, `niceStep`, `niceTicks`) and logarithmic tick generation (`logTicks`).
- Frozen Python reference oracle vectors plus monotonicity, clamping, and invertibility property tests.
