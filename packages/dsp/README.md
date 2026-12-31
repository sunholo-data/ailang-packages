# sunholo/dsp

Filter, resample and measure signals represented as arrays of floats.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/dsp" = { path = "../ailang-packages/packages/dsp" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/array (toList)
import pkg/sunholo/dsp/conv (filterFir)

test "average each sample with its predecessor" {
  let smooth = filterFir(#[0.5, 0.5], #[2.0, 4.0, 8.0]);
  toList(smooth) == [1.0, 3.0, 6.0]
}
```

The causal FIR filter in `conv` treats samples before the start as zero.
For other output lengths, use `convolve` with `Full`, `Same` or `Valid`.
Use `biquad` to design and apply second-order filters and `signal` for
`rms`, `peakAmplitude` and `resampleLinear`.

See [AGENT.md](AGENT.md) for the full guide.
