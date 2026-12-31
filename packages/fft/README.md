# sunholo/fft

Transform real or complex samples into frequency bins and compute magnitude
or power spectra.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/fft" = { path = "../ailang-packages/packages/fft" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/array (toList)
import pkg/sunholo/fft/fft (rfft, magnitudes)

test "a constant signal has only a DC component" {
  let spectrum = rfft(#[2.0, 2.0, 2.0, 2.0]);
  toList(magnitudes(spectrum)) == [8.0, 0.0, 0.0]
}
```

The `fft` module provides `fft`, `ifft` and the real-input half spectrum
`rfft`. Power-of-two lengths use the fast radix-2 algorithm. Other lengths
use a quadratic-time DFT. Use `window` to taper samples before transforming
and `complex` for arithmetic on the resulting bins.

See [AGENT.md](AGENT.md) for the full guide.
