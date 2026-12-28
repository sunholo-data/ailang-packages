# Changelog

## 0.2.0

- `niceNum` has new code, in the new module `sunholo/scales/nice`: ported from `nicenum` in Paul Heckbert's
  `Label.c` (Graphics Gems), with its licence in `AGENT.md`. Imports stay the same.
- Results are the same except in the last digits for some very large or small ranges, and right next to powers
  of ten, where the power of ten is now found exactly.
- `nice_test.ail` holds results printed by the compiled C; `tools/compare_label_c.py` in the repository compares more.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs. The 105 to 543 example is from Heckbert (1990).
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/scales/scale`: `LinearScale`, `LogScale`, `BandScale`, `ThresholdScale[a]`, with safe `Result`/`Option` constructors and inverses (`linearScale`, `applyLinear`, `invertLinear`, `clampLinear`, `logScale`, `applyLog`, `invertLog`, `bandScale`, `bandStep`, `bandwidth`, `applyBand`, `thresholdScale`, `thresholdIndex`, `applyThreshold`).
- `sunholo/scales/ticks`: Heckbert (1990) nice axis numbers (`niceNum`, `niceDomain`, `niceStep`, `niceTicks`) and logarithmic tick generation (`logTicks`).
- Frozen Python reference oracle vectors plus monotonicity, clamping, and invertibility property tests.
