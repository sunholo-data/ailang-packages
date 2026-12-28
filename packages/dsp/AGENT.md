# sunholo/dsp

Pure digital signal processing over `Array[float]`. Zero external package dependencies and zero effects (`[effects] max = []`).

> Requires AILANG `>=1.7.0` (Core-1 `std/math`: uses `hypot` and `isFinite`; `ailang.toml` keeps `>=1.6.4` during local dev against `v1.6.4-72-g0a89e37ef`).

## Modules

- `sunholo/dsp/conv` — `ConvMode` (`Full | Same | Valid`), `convolve`, `correlate`, and causal `filterFir`.
- `sunholo/dsp/biquad` — `BiquadCoeffs`, `isBiquadStable`, RBJ Audio EQ Cookbook designers (`lowpassBiquad`, `highpassBiquad`, `bandpassBiquad`, `notchBiquad`), `biquadMagnitude`, and Direct Form II Transposed `filterBiquad`.
- `sunholo/dsp/signal` — `rms`, `peakAmplitude`, `peakDb`, `zeroCrossingRate`, `normalizePeak`, `resampleLinear`, and `dcRemove`.

## Import Paths & Signatures

### `sunholo/dsp/conv`

```ailang
import pkg/sunholo/dsp/conv (ConvMode, Full, Same, Valid, convolve, correlate, filterFir)
```

Mode lengths follow NumPy: `Full` (`na + nb - 1`), `Same` (`max(na, nb)`), `Valid` (`max(na, nb) - min(na, nb) + 1`). `correlate(a, b, mode)` computes `convolve(a, reverse(b), mode)`.

### `sunholo/dsp/biquad`

```ailang
import pkg/sunholo/dsp/biquad (
  BiquadCoeffs, isBiquadStable,
  lowpassBiquad, highpassBiquad, bandpassBiquad, notchBiquad,
  biquadMagnitude, filterBiquad
)
```

Coefficients are normalized so `a0 == 1.0`. All filter designers reject non-finite inputs, `sampleRate <= 0`, `freq <= 0`, `freq >= sampleRate / 2`, and `q <= 0` by returning `None`.

### `sunholo/dsp/signal`

```ailang
import pkg/sunholo/dsp/signal (
  rms, peakAmplitude, peakDb, zeroCrossingRate, normalizePeak, resampleLinear, dcRemove
)
```

`peakDb` returns `Some(20 * log10(peak))` for positive finite peaks and `None` for empty or all-zero signals.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode conv.ail
ailang check --strict-bytecode biquad.ail
ailang check --strict-bytecode signal.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm biquad.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Audio EQ Cookbook](https://webaudio.github.io/Audio-EQ-Cookbook/audio-eq-cookbook.html) | method from | Low-pass, high-pass, band-pass and notch coefficients | Robert Bristow-Johnson; edited by Raymond Toy and Doug Schepers | [see document](https://webaudio.github.io/Audio-EQ-Cookbook/audio-eq-cookbook.html) |
| [NumPy](https://github.com/numpy/numpy) 2.5.5 | interface modelled on | full/same/valid modes of convolve and correlate | NumPy Developers | [BSD-3-Clause](https://github.com/numpy/numpy/blob/v2.5.5/LICENSE.txt) |
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | Scope of scipy.signal | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [signal (R)](https://cran.r-project.org/package=signal) 1.8-1 | interface modelled on | Scope | Uwe Ligges, Tom Short, Paul Kienzle | [GPL-2.0-only](https://cran.r-project.org/package=signal) |

Publications and standards:

- Bristow-Johnson, R. Cookbook formulae for audio equalizer biquad filter coefficients. W3C Working Group Note edition, edited by R. Toy and D. Schepers. <https://webaudio.github.io/Audio-EQ-Cookbook/audio-eq-cookbook.html> — Biquad coefficients.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/dsp) holds the same list for programs.
