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

Symmetric definitions matching NumPy (`n <= 0 -> []`, `n == 1 -> [1.0]`, `n > 1 -> denom = n - 1`).

### `sunholo/fft/fft`

```ailang
import pkg/sunholo/fft/fft (
  isPowerOfTwo, nextPowerOfTwo, fft, ifft, rfft, magnitudes, powerSpectrum, fftFreqs
)
```

- Power-of-two lengths run iterative Cooley-Tukey radix-2 FFT using single-copy `std/array.updateMany` per butterfly stage (`O(n log n)`).
- Non-power-of-two lengths fall back to exact DFT (`O(n^2)`) so arbitrary lengths work cleanly.
- `ifft(X) = conj(fft(conj(X))) / N`.
- `rfft(x)` returns length `(n / 2) + 1` matching `numpy.fft.rfft` (`[]` for empty input).
- `powerSpectrum(X)` computes `|X[k]|^2`, satisfying Parseval's theorem: `sum(|x|^2) == sum(powerSpectrum(fft(x))) / n`.
- `fftFreqs(n, sampleRate)` matches `numpy.fft.fftfreq(n, d=1.0/sampleRate)`.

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

## Credits & Inspiration

API inspired by `numpy.fft` and `scipy.signal.windows`, implementing the Cooley-Tukey (1965) radix-2 FFT/IFFT with exact DFT fallback plus Hann, Hamming, and Blackman window functions.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
