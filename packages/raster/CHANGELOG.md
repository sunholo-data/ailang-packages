# Changelog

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
