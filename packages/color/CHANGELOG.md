# Changelog

## 0.2.1

- **`plasma` and `cividis` return different colours.** The old stops were approximate. They now come from the
  published tables at the same evenly spaced positions as `viridis`, which was already right.
- `cividis` follows the table in Matplotlib 3.11.2, which differs a little from the authors' own files.
- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on, with third-party notices.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 `colorsys` for HSL; for Lab and WCAG, formulas the writing agent coded itself in plain Python, not the credited programs.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate.

## 0.2.0

- Switched CIE L\*a\*b\* `labF` from `pow(t, 1.0 / 3.0)` to Core-1 `std/math.cbrt` (requires AILANG >= 1.7.0).
- Added linearized-RGB reuse APIs in `sunholo/color/convert`: `LinearRgb`, `LabWithLuminance`, `linearizeRgb`, `rgbToLabFromLinear`, `relativeLuminanceFromLinear`, `rgbToLabWithLum`, and `contrastRatioFromLuminance`.
- Computing Lab + WCAG luminance/contrast per pixel via `rgbToLabWithLum` + `contrastRatioFromLuminance` reduces `pow()` calls from 9 to 3 per pixel while preserving all `0.1.0` exports and oracle results.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/color/types`: `Rgb`, `Rgba`, `Hsl`, `Lab` record types, clamping helpers (`clampByte`, `clampUnit`), and safe constructors.
- `sunholo/color/convert`: `fromHex`, `toHex`, `fromHexRgba`, `toHexRgba`, `rgbToHsl`, `hslToRgb`, `rgbToLab`, `labToRgb`, `lerpRgb`, `lerpLab`, `deltaE76`, `relativeLuminance`, `contrastRatio`, `meetsWcagAA`, `meetsWcagAALarge`, `meetsWcagAAA`, `meetsWcagAAALarge`.
- `sunholo/color/palette`: `okabeIto`, `brewerSet2`, `brewerBlues`, `viridis`, `plasma`, `cividis`, `samplePalette`, and `samplePaletteLab`.
- Frozen Python reference oracle vectors for sRGB/HSL/Lab/WCAG contrast plus round-trip and luminance monotonicity property tests.
