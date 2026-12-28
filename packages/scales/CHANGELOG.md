# Changelog

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/scales/scale`: `LinearScale`, `LogScale`, `BandScale`, `ThresholdScale[a]`, with safe `Result`/`Option` constructors and inverses (`linearScale`, `applyLinear`, `invertLinear`, `clampLinear`, `logScale`, `applyLog`, `invertLog`, `bandScale`, `bandStep`, `bandwidth`, `applyBand`, `thresholdScale`, `thresholdIndex`, `applyThreshold`).
- `sunholo/scales/ticks`: Heckbert (1990) nice axis numbers (`niceNum`, `niceDomain`, `niceStep`, `niceTicks`) and logarithmic tick generation (`logTicks`).
- Frozen Python reference oracle vectors plus monotonicity, clamping, and invertibility property tests.
