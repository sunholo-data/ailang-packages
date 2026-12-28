# sunholo/color — Agent Guide

Layer 1 pure color package (`[effects] max = []`, zero external package dependencies).

Requires AILANG >= 1.7.0 (Core-1 `std/math.cbrt`). Local development keeps `ailang = ">=1.6.4"` in `ailang.toml`.

## Import Paths

```ailang
import pkg/sunholo/color/types (Rgb, Rgba, Hsl, Lab, clampByte, clampUnit, normalizeHue, rgb, rgba, hsl, lab, toRgba, toRgb)
import pkg/sunholo/color/convert (LinearRgb, LabWithLuminance, fromHex, toHex, fromHexRgba, toHexRgba, rgbToHsl, hslToRgb, linearizeRgb, rgbToLabFromLinear, relativeLuminanceFromLinear, rgbToLabWithLum, rgbToLab, labToRgb, lerpRgb, lerpLab, deltaE76, relativeLuminance, contrastRatioFromLuminance, contrastRatio, meetsWcagAA, meetsWcagAALarge, meetsWcagAAA, meetsWcagAAALarge)
import pkg/sunholo/color/palette (okabeIto, brewerSet2, brewerBlues, viridis, plasma, cividis, samplePalette, samplePaletteLab)
```

## Module Signatures

### `sunholo/color/types`

- `type Rgb = { r: int, g: int, b: int }` (channels in `0..255`)
- `type Rgba = { r: int, g: int, b: int, a: float }` (channels in `0..255`, alpha in `[0.0, 1.0]`)
- `type Hsl = { h: float, s: float, l: float }` (`h` in `[0.0, 360.0)`, `s`/`l` in `[0.0, 1.0]`)
- `type Lab = { l: float, a: float, b: float }` (CIE L\*a\*b\* with D65 white point, `l` in `[0.0, 100.0]`)
- `clampByte(x: int) -> int`
- `clampUnit(x: float) -> float`
- `normalizeHue(h: float) -> float`
- `rgb(r: int, g: int, b: int) -> Rgb`
- `rgba(r: int, g: int, b: int, a: float) -> Rgba`
- `hsl(h: float, s: float, l: float) -> Hsl`
- `lab(l: float, a: float, b: float) -> Lab`
- `toRgba(c: Rgb, a: float) -> Rgba`
- `toRgb(c: Rgba) -> Rgb`

### `sunholo/color/convert`

- `fromHex(s: string) -> Result[Rgb, string]` — parses `#RGB`, `RGB`, `#RRGGBB`, `RRGGBB` (case-insensitive, trimmed).
- `toHex(c: Rgb) -> string` — lowercase `#rrggbb` with clamped channels.
- `fromHexRgba(s: string) -> Result[Rgba, string]` — parses `#RGB`, `#RGBA`, `#RRGGBB`, `#RRGGBBAA` (optional `#`).
- `toHexRgba(c: Rgba) -> string` — lowercase `#rrggbbaa`.
- `rgbToHsl(c: Rgb) -> Hsl` / `hslToRgb(c: Hsl) -> Rgb`
- `type LinearRgb = { r: float, g: float, b: float }` — linearized sRGB channels in `[0.0, 1.0]`.
- `type LabWithLuminance = { lab: Lab, luminance: float }` — combined Lab + relative luminance from one linearization pass.
- `linearizeRgb(c: Rgb) -> LinearRgb` — applies sRGB transfer once (at most 3 `pow` calls).
- `rgbToLabFromLinear(lin: LinearRgb) -> Lab` — Lab conversion from linear RGB (0 `pow` calls; uses Core-1 `cbrt`).
- `relativeLuminanceFromLinear(lin: LinearRgb) -> float` — WCAG luminance from linear RGB (0 `pow` calls).
- `rgbToLabWithLum(c: Rgb) -> LabWithLuminance` — computes both Lab and luminance in 1 linearization pass (3 `pow` calls instead of 9).
- `rgbToLab(c: Rgb) -> Lab` / `labToRgb(c: Lab) -> Rgb` — standard IEC 61966-2-1 sRGB ↔ XYZ (D65 `0.95047, 1.0, 1.08883`) ↔ CIE L\*a\*b\* with gamut clamping.
- `lerpRgb(c1: Rgb, c2: Rgb, t: float) -> Rgb` — clamps `t` to `[0.0, 1.0]`.
- `lerpLab(c1: Rgb, c2: Rgb, t: float) -> Rgb` — clamps `t` to `[0.0, 1.0]`, interpolates in CIE L\*a\*b\* and converts back to sRGB.
- `deltaE76(a: Lab, b: Lab) -> float` — Euclidean CIE76 distance.
- `relativeLuminance(c: Rgb) -> float` — WCAG 2.1 formula (`0.04045` threshold, `0.2126 R + 0.7152 G + 0.0722 B`).
- `contrastRatioFromLuminance(l1: float, l2: float) -> float` — `(L_hi + 0.05) / (L_lo + 0.05)` from precomputed luminances (0 `pow` calls).
- `contrastRatio(a: Rgb, b: Rgb) -> float` — `(L_hi + 0.05) / (L_lo + 0.05)` in `[1.0, 21.0]`.
- `meetsWcagAA(fg: Rgb, bg: Rgb) -> bool` (`>= 4.5`)
- `meetsWcagAALarge(fg: Rgb, bg: Rgb) -> bool` (`>= 3.0`)
- `meetsWcagAAA(fg: Rgb, bg: Rgb) -> bool` (`>= 7.0`)
- `meetsWcagAAALarge(fg: Rgb, bg: Rgb) -> bool` (`>= 4.5`)

### `sunholo/color/palette`

- `okabeIto() -> [Rgb]` (8 colorblind-safe categorical colors)
- `brewerSet2() -> [Rgb]` (8 ColorBrewer Set2 colors)
- `brewerBlues() -> [Rgb]` (9 ColorBrewer Blues sequential colors)
- `viridis() -> [Rgb]` (9-stop sequential colormap)
- `plasma() -> [Rgb]` (9-stop sequential colormap)
- `cividis() -> [Rgb]` (9-stop CVD-safe sequential colormap)
- `samplePalette(palette: [Rgb], t: float) -> Option[Rgb]` — linear sRGB ramp sampling (`None` if empty).
- `samplePaletteLab(palette: [Rgb], t: float) -> Option[Rgb]` — CIE L\*a\*b\* perceptual ramp sampling (`None` if empty).

## Oracle Tolerances & Conventions

- Reference oracle vectors in `color_test.ail` were computed offline with Python 3 (`colorsys`, IEC 61966-2-1 sRGB/XYZ/Lab matrices, WCAG 2.1 luminance/contrast).
- Float tolerances: `1e-4` for HSL/Lab/luminance/contrast oracle checks; exact integer equality for RGB round-trips.
- `rgbToLab`/`labToRgb` uses D65 white point (`Xn = 0.95047, Yn = 1.0, Zn = 1.08883`), matching CSS Color 4 / Matplotlib / d3 conventions.

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode types.ail convert.ail palette.ail
ailang test --package .
ailang pkg quality --strict .
```

## Credits & Inspiration

Color-space conversions and palettes are inspired by **Python `colorsys`**, **R viridis** / **Matplotlib** perceptually uniform colormaps (*viridis*, *plasma*, *cividis*), **R RColorBrewer** (Cynthia Brewer), and the **Okabe-Ito** Color Universal Design palette. Transfer functions, perceptual metrics, and contrast checks follow **IEC 61966-2-1 (sRGB)**, **CIE 1976 L\*a\*b\* (D65) / CIE76**, and **W3C WCAG 2.1**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
