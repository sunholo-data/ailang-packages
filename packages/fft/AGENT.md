# sunholo/fft

Pure complex arithmetic, FFT/IFFT (iterative Cooley-Tukey radix-2 with exact DFT fallback), real half-spectrum FFT, magnitude/power spectra, frequency bins, and classic window functions over `Array[float]`. Zero external package dependencies and zero effects (`[effects] max = []`).

> Requires AILANG `>=1.7.0` (Core-1 `std/math`: uses `hypot` and `isFinite`; `ailang.toml` keeps `>=1.6.4` during local dev against `v1.6.4-72-g0a89e37ef`).

## Modules

- `sunholo/fft/complex` — `Complex` record and arithmetic (`cMag` uses overflow-safe `std/math.hypot`).
- `sunholo/fft/window` — Symmetric `hannWindow`, `hammingWindow`, `blackmanWindow`, and `applyWindow`.
- `sunholo/fft/fft` — `isPowerOfTwo`, `nextPowerOfTwo`, `fft`, `ifft`, `rfft`, `magnitudes`, `powerSpectrum`, `fftFreqs`.

## Import Paths & Signatures

### `sunholo/fft/complex`

```ailang
import pkg/sunholo/fft/complex (
  Complex, cZero, cAdd, cSub, cMul, cScale, cConj, cMagSq, cMag, cPhase, cFromPolar
)
```

- `type Complex = { re: float, im: float } deriving (Eq)`
- `cMag(z)` uses `std/math.hypot` so large inputs like `1e200 + 1e200i` do not overflow.

### `sunholo/fft/window`

```ailang
import pkg/sunholo/fft/window (hannWindow, hammingWindow, blackmanWindow, applyWindow)
```

Symmetric definitions, as in NumPy (`n <= 0 -> []`, `n == 1 -> [1.0]`, `n > 1 -> denom = n - 1`).

### `sunholo/fft/fft`

```ailang
import pkg/sunholo/fft/fft (
  isPowerOfTwo, nextPowerOfTwo, fft, ifft, rfft, magnitudes, powerSpectrum, fftFreqs
)
```

- Power-of-two lengths run iterative Cooley-Tukey radix-2 FFT using single-copy `std/array.updateMany` per butterfly stage (`O(n log n)`).
- Non-power-of-two lengths fall back to exact DFT (`O(n^2)`) so arbitrary lengths work cleanly.
- `ifft(X) = conj(fft(conj(X))) / N`.
- `rfft(x)` returns length `(n / 2) + 1` as `numpy.fft.rfft` does (`[]` for empty input).
- `powerSpectrum(X)` computes `|X[k]|^2`, satisfying Parseval's theorem: `sum(|x|^2) == sum(powerSpectrum(fft(x))) / n`.
- `fftFreqs(n, sampleRate)` uses the order of `numpy.fft.fftfreq(n, d=1.0/sampleRate)`.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode complex.ail
ailang check --strict-bytecode window.ail
ailang check --strict-bytecode fft.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm fft.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [NumPy](https://github.com/numpy/numpy) 2.5.5 | interface modelled on | rfft, fftfreq and symmetric window conventions | NumPy Developers | [BSD-3-Clause](https://github.com/numpy/numpy/blob/v2.5.5/LICENSE.txt) |
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | scipy.signal.windows | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |

Publications and standards:

- Cooley, J. W. and Tukey, J. W. (1965). An algorithm for the machine calculation of complex Fourier series. Mathematics of Computation 19(90), 297-301. <https://doi.org/10.1090/S0025-5718-1965-0178586-1> — Radix-2 FFT.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/fft) holds the same list for programs.
