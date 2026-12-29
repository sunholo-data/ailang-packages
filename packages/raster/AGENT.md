# sunholo/raster — Agent Guide

Layer 3 pure raster image codec, pixel ops & chart drawing package (`[effects] max = []`, zero external package dependencies).

Requires AILANG >=1.7.0 (`std/bytes` and `std/deflate`).

## Import Paths

```ailang
import pkg/sunholo/raster/types (Pixel, Image, RasterError, clampByte, makeImage, getPixel, setPixel, imageEquals, errorMessage)
import pkg/sunholo/raster/crc (crc32)
import pkg/sunholo/raster/ppm (encodePpm, decodePpm)
import pkg/sunholo/raster/png (encodePng, decodePng)
import pkg/sunholo/raster/ops (grayscale, flipHorizontal, crop, boxBlur)
import pkg/sunholo/raster/draw (fillRect, drawLine, drawText, font, glyphWidth, glyphHeight, glyphAdvance, textWidth)
```

## Module Signatures

### `sunholo/raster/types`

- `type Pixel = { r: int, g: int, b: int, a: int }` (channels in `0..255`)
- `type Image = { width: int, height: int, rgba: Array[int] }` (row-major RGBA8, length `width * height * 4`)
- `type RasterError = InvalidDimensions(int, int) | InvalidSignature | InvalidHeader(string) | CrcMismatch(string) | UnsupportedFormat(string) | CompressionError(string) | TruncatedData(string) | TrailingBytes(int) | InvalidRegion(string)`
- `clampByte(x: int) -> int`
- `makeImage(width: int, height: int, fill: Pixel) -> Image` — clamps negative dimensions to `0` and pixel channels to `0..255`.
- `getPixel(img: Image, x: int, y: int) -> Option[Pixel]` — O(1) bounds-checked access.
- `setPixel(img: Image, x: int, y: int, p: Pixel) -> Image` — single-copy `Array.updateMany` (no-op if out of bounds).
- `imageEquals(a: Image, b: Image) -> bool`
- `errorMessage(e: RasterError) -> string`

### `sunholo/raster/crc`

- `crc32(data: bytes) -> int` — pure IEEE 802.3 CRC-32 (reflected polynomial `0xedb88320`, 256-entry `Array[int]` lookup table), returns unsigned 32-bit value in `[0, 0xffffffff]`.

### `sunholo/raster/ppm`

- `encodePpm(img: Image) -> Result[bytes, RasterError]` — writes binary `P6\n<w> <h>\n255\n` + RGB bytes (drops alpha).
- `decodePpm(data: bytes) -> Result[Image, RasterError]` — parses `P6` header (allows `#` comment lines), requires `maxval == 255` and exact `width * height * 3` pixel bytes (sets alpha = `255`).

### `sunholo/raster/png`

- `encodePng(img: Image) -> Result[bytes, RasterError]` — writes standard PNG signature, 13-byte `IHDR` (8-bit RGBA, color type 6, non-interlaced), zlib-compressed `IDAT` (filter type 0 None per scanline), and `IEND`, all with pure IEEE CRC-32 checksums.
- `decodePng(data: bytes) -> Result[Image, RasterError]` — verifies PNG signature, validates chunk CRCs, parses `IHDR` (8-bit non-interlaced RGBA color type 6 or RGB color type 2), concatenates multiple `IDAT` chunks, decompresses via `std/deflate.zlibDecompressBytes`, and unfilters scanlines for PNG filter types `0` (None), `1` (Sub), `2` (Up), `3` (Average), and `4` (Paeth).

### `sunholo/raster/ops`

- `grayscale(img: Image) -> Image` — ITU-R BT.601 `round(0.299*r + 0.587*g + 0.114*b)`, preserving alpha.
- `flipHorizontal(img: Image) -> Image` — horizontal mirror (involution).
- `crop(img: Image, x: int, y: int, w: int, h: int) -> Result[Image, RasterError]` — bounds-checked sub-image extraction.
- `boxBlur(img: Image, radius: int) -> Image` — clamped-border `(2r+1) x (2r+1)` box blur on all 4 RGBA channels (`radius <= 0` returns `img`).

### `sunholo/raster/draw`

Chart drawing primitives (0.2.0+). All pure; each collects its pixel writes and applies them with one `Array.updateMany`, so a primitive costs one array copy regardless of how many pixels it touches (unlike `setPixel`, which copies per pixel).

- `fillRect(img: Image, x: int, y: int, w: int, h: int, color: Pixel) -> Image` — filled rectangle, clipped to bounds; `w <= 0` or `h <= 0` returns `img` unchanged (contract requires `w >= 0 && h >= 0`).
- `drawLine(img: Image, x0: int, y0: int, x1: int, y1: int, color: Pixel) -> Image` — Bresenham line, any direction, clipped to bounds; a degenerate line plots one pixel.
- `drawText(img: Image, x: int, y: int, text: string, color: Pixel) -> Image` — text at `(x, y)` (top-left of the first glyph) in the built-in font; the input is uppercased; characters not in the font (e.g. `?`, lowercase after uppercasing that have no glyph) are skipped — nothing drawn — but still advance the cursor by 6 px.
- `font() -> Map[string, [int]]` — built-in 5x7 font: 7 rows of 5 bits per glyph, bit 4 = leftmost column. Covers `A-Z`, `0-9` and `space ! ( ) + , - . / 0-9 : < > %` (49 glyphs).
- `glyphWidth() -> int` (5), `glyphHeight() -> int` (7), `glyphAdvance() -> int` (6 = width + 1 px spacing).
- `textWidth(text: string) -> int` — `6 * len - 1` px (`0` for the empty string); use to centre or right-align labels.

Example: bar chart with axis and label

```ailang
import pkg/sunholo/raster/types (makeImage, pixel)
import pkg/sunholo/raster/draw (fillRect, drawLine, drawText, textWidth)

let canvas = makeImage(120, 80, pixel(255, 255, 255, 255));
let withAxes = drawLine(fillRect(canvas, 10, 40, 20, 30, pixel(66, 133, 244, 255)), 0, 79, 119, 79, pixel(0, 0, 0, 255));
let labelled = drawText(withAxes, (120 - textWidth("SALES")) / 2, 0, "SALES", pixel(0, 0, 0, 255))
```

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode crc.ail
ailang check --strict-bytecode ppm.ail
ailang check --strict-bytecode png.ail
ailang check --strict-bytecode ops.ail
ailang check --strict-bytecode draw.ail
ailang test --package .
HOME=/tmp AILANG_DEV_STDLIB=1 ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Netpbm PPM format](https://netpbm.sourceforge.net/doc/ppm.html) | specification | binary P6 files | The Netpbm project | [see document](https://netpbm.sourceforge.net/doc/ppm.html) |
| [Pillow](https://github.com/python-pillow/Pillow) 13.0.0 | general inspiration | Scope of the image functions | Jeffrey 'Alex' Clark and contributors; Fredrik Lundh; Secret Labs AB | [MIT-CMU](https://github.com/python-pillow/Pillow/blob/13.0.0/LICENSE) |
| [PyPNG](https://github.com/drj11/pypng) | general inspiration | Scope of the image functions | David Jones and contributors | [MIT](https://github.com/drj11/pypng/blob/main/LICENCE) |
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | answers checked against | CRC values, compressed data and reading back the PNG output | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- W3C (2003). Portable Network Graphics (PNG) Specification (Second Edition). W3C Recommendation, 10 November 2003. <https://www.w3.org/TR/2003/REC-PNG-20031110/> — File format.
- ITU-R Recommendation BT.601. Studio encoding parameters of digital television for standard 4:3 and wide-screen 16:9 aspect ratios. — Grayscale weights.

Expected values in the tests: Python 3.14.5 `zlib`, which was run for CRC values, compressed data and reading back the PNG output.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/raster) holds the same list for programs.
