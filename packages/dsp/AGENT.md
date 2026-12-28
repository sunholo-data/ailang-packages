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

Mode lengths match NumPy: `Full` (`na + nb - 1`), `Same` (`max(na, nb)`), `Valid` (`max(na, nb) - min(na, nb) + 1`). `correlate(a, b, mode)` computes `convolve(a, reverse(b), mode)`.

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

## Credits & Inspiration

API inspired by `scipy.signal` and R `signal`, implementing Robert Bristow-Johnson's Audio EQ Cookbook biquad filter coefficient formulas (`lowpassBiquad`, `highpassBiquad`, `bandpassBiquad`, `notchBiquad`) and Direct Form II Transposed filtering.

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
