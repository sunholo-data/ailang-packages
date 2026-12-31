# sunholo/raster

Create and transform RGBA images in memory and convert them to PNG or binary PPM
bytes. This package is pure and requires no effects.

With `ailang-packages` next to your project, add the following to `ailang.toml`.

```toml
[dependencies]
"sunholo/raster" = { path = "../ailang-packages/packages/raster" }
```

Save the example as `example_test.ail` in your project root. Replace `demo/charts`
with your package name, then run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/charts/example_test

import std/result (unwrap)
import pkg/sunholo/raster/types (makeImage, imageEquals)
import pkg/sunholo/raster/png (encodePng, decodePng)

test "preserve transparency through a PNG round trip" {
  let tile = makeImage(2, 2, { r: 20, g: 90, b: 160, a: 128 });
  let encoded = unwrap(encodePng(tile));
  imageEquals(tile, unwrap(decodePng(encoded)))
}
```

Use `types` for pixel access and `ops` for cropping, blurring, mirroring and
grayscale. Choose `png` for transparency. The `ppm` encoder drops alpha and the
decoder sets it to 255. The `crc` module exposes `crc32` for byte checksums.

See [AGENT.md](AGENT.md) for the full guide.
