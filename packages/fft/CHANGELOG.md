# Changelog

## 0.1.1

- `rfftN(x, n)` in `sunholo/fft/fft`: real FFT with an explicit transform length, truncating the input to its first `n` samples when longer and zero-padding to `n` when shorter, like `numpy.fft.rfft(x, n)`; returns `None` when `n <= 0`.
- `spectrogram(x, windowLength, hop)` in `sunholo/fft/fft`: short-time transform — frames of `windowLength` samples at offsets `0, hop, 2*hop, ...`, zero-padding the signal (`stftPaddedLength`) so the final frame is full, multiplying each frame by the symmetric Hann window, and transforming with `rfft`. Returns `None` when `windowLength <= 0` or `hop <= 0`.
- `stftFrameCount(signalLength, windowLength, hop)` and `stftPaddedLength(signalLength, windowLength, hop)` expose the frame count and padded signal size.
- Tests: `rfftN` against manually padded/truncated signals plus an exact frozen oracle, `spectrogram` frames against hand-rolled windowed frames plus an exact frozen oracle for the padded frame, and a frame-geometry property (`stftFrameCount`/`stftPaddedLength` invariants).
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate.

## 0.1.0

Initial release of `sunholo/fft`:
- Complex number arithmetic (`sunholo/fft/complex`): `Complex` record, `cZero`, `cAdd`, `cSub`, `cMul`, `cScale`, `cConj`, `cMag` (overflow-safe via `std/math.hypot`), `cMagSq`, `cPhase` (`std/math.atan2`), and `cFromPolar`.
- Window functions (`sunholo/fft/window`): symmetric `hannWindow`, `hammingWindow`, `blackmanWindow`, and `applyWindow`.
- Spectral transforms (`sunholo/fft/fft`): `isPowerOfTwo`, `nextPowerOfTwo`, iterative Cooley-Tukey radix-2 `fft`/`ifft` with exact DFT fallback for non-power-of-two lengths, `rfft`, `magnitudes`, `powerSpectrum`, and `fftFreqs`.
- Frozen Python reference oracle tests, Parseval's theorem, round-trip `ifft(fft(x)) ≈ x`, arbitrary-length DFT checks, and property tests.
