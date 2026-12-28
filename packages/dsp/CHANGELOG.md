# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

Initial release of `sunholo/dsp`:
- Convolution and FIR filtering (`sunholo/dsp/conv`): `ConvMode` (`Full | Same | Valid`), `convolve`, `correlate` (matching NumPy conventions), and causal `filterFir`.
- Biquad filters (`sunholo/dsp/biquad`): `BiquadCoeffs`, Jury stability check `isBiquadStable`, RBJ Audio EQ Cookbook designers (`lowpassBiquad`, `highpassBiquad`, `bandpassBiquad`, `notchBiquad`), `biquadMagnitude` response evaluator, and Direct Form II Transposed `filterBiquad`.
- Signal analysis and conditioning (`sunholo/dsp/signal`): `rms`, `peakAmplitude`, `peakDb`, `zeroCrossingRate`, `normalizePeak`, `resampleLinear`, and `dcRemove`.
- Frozen Python reference oracle tests (convolution, correlation, RBJ coefficients, impulse responses, DC/cutoff/Nyquist attenuation, signal metrics) and stability/bounds property tests.
