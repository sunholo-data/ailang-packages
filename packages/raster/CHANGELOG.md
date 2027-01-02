# Changelog

## 0.2.0

- New module `sunholo/raster/draw` (chart drawing primitives, all pure, `[effects] max` unchanged):
  - `fillRect(img, x, y, w, h, color) -> Image` — filled rectangle, clipped to the image bounds; non-positive sizes return the image unchanged.
  - `drawLine(img, x0, y0, x1, y1, color) -> Image` — Bresenham line, clipped to bounds, any direction.
  - `drawText(img, x, y, text, color) -> Image` — text with the small built-in font; input is uppercased; characters not in the font are skipped (nothing drawn) but still advance the cursor.
  - `font() -> Map[string, [int]]` — the built-in 5x7 font: one 5-bit row per line, bit 4 = leftmost column. Covers `A-Z`, `0-9` and chart punctuation (`space ! ( ) + , - . / 0-9 : < > %`).
  - `glyphWidth() -> int` (5), `glyphHeight() -> int` (7), `glyphAdvance() -> int` (6), `textWidth(text) -> int` (`6 * len - 1` px, `0` for the empty string).
  - Every primitive collects its `(index, value)` writes and applies them with one `Array.updateMany`, so drawing costs one array copy per primitive instead of one per pixel (`setPixel` copies the whole picture for every pixel — the motivation came from a 127-line demo canvas built only from `setPixel`).
  - Contracts on the exported primitives (dimensions and buffer length preserved; `fillRect` requires non-negative sizes) plus unit tests in `raster_test.ail` for rendering, clipping, glyph bitmaps and metrics; the boot smoke check now exercises all three primitives.
- `ailang.toml`: `sunholo/raster/draw` added to `[exports] modules`; version 0.2.0, `[release] kind = feature`.

## 0.1.2

- `AGENT.md`: the AILANG version needed is 1.7.0, as `ailang.toml` says, not 1.8.0. No behaviour change.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 `zlib`, which was run for CRC values, compressed data and reading back the PNG output.
- No behaviour change.

## 0.1.0

- Initial Layer 3 pure raster image package (`[effects] max = []`, zero external package dependencies).
- `sunholo/raster/types`: `Pixel`, `Image` (`{ width: int, height: int, rgba: Array[int] }`), `RasterError` ADT, `clampByte`, `makeImage`, `fromPixels`, `getPixel`, `setPixel`, `imageEquals`, `errorMessage`.
- `sunholo/raster/crc`: pure IEEE 802.3 table-driven `crc32(data: bytes) -> int`.
- `sunholo/raster/ppm`: pure binary PPM (`P6`) `encodePpm` and `decodePpm` (supports `#` comments, verifies `maxval == 255` and exact byte count).
- `sunholo/raster/png`: pure PNG `encodePng` (8-bit RGBA, IHDR, zlib IDAT with filter 0, IEND, pure CRC-32) and `decodePng` (validates signature, chunk CRCs, IHDR, supports 8-bit RGBA color type 6 and RGB color type 2 with unfiltering for PNG filters 0–4).
- `sunholo/raster/ops`: pure `grayscale` (BT.601 luminance preserving alpha), `flipHorizontal`, bounds-checked `crop`, and clamped-border `boxBlur`.
- Frozen Python 3 `zlib`/`struct` oracle tests, CRC-32 vectors, and round-trip/involution property tests.
