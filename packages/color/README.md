# sunholo/color

Convert RGB, HSL and Lab colors, sample palettes and check text contrast.
This package is pure and requires no effects.

With `ailang-packages` beside your project, add this dependency to `ailang.toml`.

```toml
[dependencies]
"sunholo/color" = { path = "../ailang-packages/packages/color" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/color/types (rgb)
import pkg/sunholo/color/convert (meetsWcagAA)

test "choose dark text on a white background" {
  let paper = rgb(255, 255, 255);
  meetsWcagAA(rgb(32, 32, 32), paper) &&
  !meetsWcagAA(rgb(200, 200, 200), paper)
}
```

Use `types` to construct colors and `convert` for hex strings, color space
conversions and WCAG contrast checks. In `palette`, use `okabeIto` for
categories or `viridis` for a continuous scale.

See [AGENT.md](AGENT.md) for the full guide.
