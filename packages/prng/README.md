# sunholo/prng

Generate reproducible pseudorandom samples with SplitMix64 and explicit
generator state.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/prng" = { path = "../ailang-packages/packages/prng" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/prng/rng (fromSeed, nextRange)

test "advance the generator and replay the first roll" {
  let (first, state) = nextRange(1, 7, fromSeed(42));
  let (second, _) = nextRange(1, 7, state);
  let (again, _) = nextRange(1, 7, fromSeed(42));
  first == again && second >= 1 && second <= 6
}
```

In `rng`, `nextRange` excludes the upper bound. Pass the returned state to
the next draw, or use `split` to create two streams. Use `dist` for normal,
Poisson and other distributions and `sample` for shuffling and bootstrap
resampling.

See [AGENT.md](AGENT.md) for the full guide.
