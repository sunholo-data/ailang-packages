# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/fft`:
- Complex number arithmetic (`sunholo/fft/complex`): `Complex` record, `cZero`, `cAdd`, `cSub`, `cMul`, `cScale`, `cConj`, `cMag` (overflow-safe via `std/math.hypot`), `cMagSq`, `cPhase` (`std/math.atan2`), and `cFromPolar`.
- Window functions (`sunholo/fft/window`): symmetric `hannWindow`, `hammingWindow`, `blackmanWindow`, and `applyWindow`.
- Spectral transforms (`sunholo/fft/fft`): `isPowerOfTwo`, `nextPowerOfTwo`, iterative Cooley-Tukey radix-2 `fft`/`ifft` with exact DFT fallback for non-power-of-two lengths, `rfft`, `magnitudes`, `powerSpectrum`, and `fftFreqs`.
- Frozen Python reference oracle tests, Parseval's theorem, round-trip `ifft(fft(x)) ≈ x`, arbitrary-length DFT checks, and property tests.
