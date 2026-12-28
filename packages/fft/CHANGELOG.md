# Changelog

## 0.1.0

Initial release of `sunholo/fft`:
- Complex number arithmetic (`sunholo/fft/complex`): `Complex` record, `cZero`, `cAdd`, `cSub`, `cMul`, `cScale`, `cConj`, `cMag` (overflow-safe via `std/math.hypot`), `cMagSq`, `cPhase` (`std/math.atan2`), and `cFromPolar`.
- Window functions (`sunholo/fft/window`): symmetric `hannWindow`, `hammingWindow`, `blackmanWindow`, and `applyWindow`.
- Spectral transforms (`sunholo/fft/fft`): `isPowerOfTwo`, `nextPowerOfTwo`, iterative Cooley-Tukey radix-2 `fft`/`ifft` with exact DFT fallback for non-power-of-two lengths, `rfft`, `magnitudes`, `powerSpectrum`, and `fftFreqs`.
- Frozen Python reference oracle tests, Parseval's theorem, round-trip `ifft(fft(x)) ≈ x`, arbitrary-length DFT checks, and property tests.
