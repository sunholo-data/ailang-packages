# Changelog

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/color/types`: `Rgb`, `Rgba`, `Hsl`, `Lab` record types, clamping helpers (`clampByte`, `clampUnit`), and safe constructors.
- `sunholo/color/convert`: `fromHex`, `toHex`, `fromHexRgba`, `toHexRgba`, `rgbToHsl`, `hslToRgb`, `rgbToLab`, `labToRgb`, `lerpRgb`, `lerpLab`, `deltaE76`, `relativeLuminance`, `contrastRatio`, `meetsWcagAA`, `meetsWcagAALarge`, `meetsWcagAAA`, `meetsWcagAAALarge`.
- `sunholo/color/palette`: `okabeIto`, `brewerSet2`, `brewerBlues`, `viridis`, `plasma`, `cividis`, `samplePalette`, and `samplePaletteLab`.
- Frozen Python reference oracle vectors for sRGB/HSL/Lab/WCAG contrast plus round-trip and luminance monotonicity property tests.
