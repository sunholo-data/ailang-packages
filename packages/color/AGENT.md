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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [ColorBrewer](https://colorbrewer2.org/) 2.0 | data from | Set2 and Blues palettes | Cynthia Brewer, Mark Harrower and The Pennsylvania State University | [Apache-2.0](https://github.com/axismaps/colorbrewer/blob/master/LICENCE.txt) |
| [mpl-colormaps](https://github.com/BIDS/colormap) | data from | Viridis and plasma colour stops | Nathaniel Smith and Stefan van der Walt | [CC0-1.0](https://github.com/BIDS/colormap/blob/master/LICENSE.txt) |
| [cmaputil (cividis)](https://github.com/pnnl/cmaputil) | data from | Cividis, the original colour map | Jamie R. Nuñez, Christopher R. Anderton, Ryan S. Renslow; Battelle Memorial Institute | [BSD-style (Battelle)](https://github.com/pnnl/cmaputil/blob/master/LICENSE) |
| [Color Universal Design palette](https://jfly.uni-koeln.de/color/) 2008 | data from | Okabe-Ito palette | Masataka Okabe and Kei Ito | [not stated](https://jfly.uni-koeln.de/color/) |
| [Bruce Lindbloom colour formulas](http://www.brucelindbloom.com/) | method from | sRGB/XYZ D65 matrices | Bruce Justin Lindbloom | [not stated](http://www.brucelindbloom.com/) |
| [Matplotlib](https://github.com/matplotlib/matplotlib) 3.11.2 | data from | Cividis colour stops; names of the colour maps | John D. Hunter, Michael Droettboom and the Matplotlib development team | [Matplotlib licence (PSF-style)](https://github.com/matplotlib/matplotlib/blob/v3.11.2/LICENSE/LICENSE) |

Publications and standards:

- Nuñez, J. R., Anderton, C. R. and Renslow, R. S. (2018). Optimizing colormaps with consideration for color vision deficiency to enable accurate interpretation of scientific data. PLOS ONE 13(7), e0199239. <https://doi.org/10.1371/journal.pone.0199239> — Cividis.
- W3C (2018). Web Content Accessibility Guidelines (WCAG) 2.1. <https://www.w3.org/TR/WCAG21/> — Contrast ratio.

Expected values in the tests: Python 3.14.5 `colorsys` for HSL; for Lab and WCAG, formulas the writing agent coded itself in plain Python, not the credited programs.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened up to version 0.2.0; for 0.2.1 the plasma and cividis stops were read from the published tables. AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/color) holds the same list for programs.

## Third-party notices

### ColorBrewer

This product includes color specifications and designs developed by Cynthia Brewer (http://colorbrewer.org/). `brewerSet2` and `brewerBlues` hold two of the schemes.

```text
Apache-Style Software License for ColorBrewer software
and ColorBrewer Color Schemes
Version 1.1


Copyright (c) 2002 Cynthia Brewer, Mark Harrower, and The
Pennsylvania State University. All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions as source code must retain the above copyright notice,
this list of conditions and the following disclaimer.
2. The end-user documentation included with the redistribution, if any, must
include the following acknowledgment: This product includes color
specifications and designs developed by Cynthia Brewer
(http://colorbrewer.org/). Alternately, this acknowledgment may appear in
the software itself, if and wherever such third-party acknowledgments
normally appear.
3. The name "ColorBrewer" must not be used to endorse or promote products
derived from this software without prior written permission. For written
permission, please contact Cynthia Brewer at cbrewer@psu.edu.
4. Products derived from this software may not be called "ColorBrewer", nor
may "ColorBrewer" appear in their name, without prior written permission of
the Cynthia Brewer.

THIS SOFTWARE IS PROVIDED "AS IS" AND ANY EXPRESSED OR IMPLIED WARRANTIES,
INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND
FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL CYNTHIA
BREWER, MARK HARROWER, OR THE PENNSYLVANIA STATE UNIVERSITY BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH
DAMAGE.


Where applicable the same conditions apply to the R code wrapper
implementing the ColorBrewer color schemes.
```

### cmaputil (cividis)

`cividis` holds nine stops of the cividis colour map.

```text
Copyright (c) 2017, Battelle Memorial Institute

1.  Battelle Memorial Institute (hereinafter Battelle) hereby grants
permission to any person or entity lawfully obtaining a copy of this software
and associated documentation files (hereinafter “the Software”) to
redistribute and use the Software in source and binary forms, with or without
modification. Such person or entity may use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and may permit
others to do so, subject to the following conditions:

+ Redistributions of source code must retain the above copyright notice, this
list of conditions and the following disclaimers.

+ Redistributions in binary form must reproduce the above copyright notice,
this list of conditions and the following disclaimer in the documentation
and/or other materials provided with the distribution.

+ Other than as used herein, neither the name Battelle Memorial Institute or
Battelle may be used in any form whatsoever without the express written
consent of Battelle.

2.  THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO,
THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED. IN NO EVENT SHALL BATTELLE OR CONTRIBUTORS BE LIABLE FOR ANY
DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

### Matplotlib

The nine stops in `cividis` are taken from the 256-entry table in Matplotlib 3.11.2 and rounded to 8 bits per channel. Nothing else in this package comes from Matplotlib.

```text
Copyright (c) 2012- Matplotlib Development Team; All Rights Reserved

License agreement for matplotlib versions 1.3.0 and later
=========================================================

1. This LICENSE AGREEMENT is between the Matplotlib Development Team
("MDT"), and the Individual or Organization ("Licensee") accessing and
otherwise using matplotlib software in source or binary form and its
associated documentation.

2. Subject to the terms and conditions of this License Agreement, MDT
hereby grants Licensee a nonexclusive, royalty-free, world-wide license
to reproduce, analyze, test, perform and/or display publicly, prepare
derivative works, distribute, and otherwise use matplotlib
alone or in any derivative version, provided, however, that MDT's
License Agreement and MDT's notice of copyright, i.e., "Copyright (c)
2012- Matplotlib Development Team; All Rights Reserved" are retained in
matplotlib  alone or in any derivative version prepared by
Licensee.

3. In the event Licensee prepares a derivative work that is based on or
incorporates matplotlib or any part thereof, and wants to
make the derivative work available to others as provided herein, then
Licensee hereby agrees to include in any such work a brief summary of
the changes made to matplotlib .

4. MDT is making matplotlib available to Licensee on an "AS
IS" basis.  MDT MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR
IMPLIED.  BY WAY OF EXAMPLE, BUT NOT LIMITATION, MDT MAKES NO AND
DISCLAIMS ANY REPRESENTATION OR WARRANTY OF MERCHANTABILITY OR FITNESS
FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF MATPLOTLIB
WILL NOT INFRINGE ANY THIRD PARTY RIGHTS.

5. MDT SHALL NOT BE LIABLE TO LICENSEE OR ANY OTHER USERS OF MATPLOTLIB
 FOR ANY INCIDENTAL, SPECIAL, OR CONSEQUENTIAL DAMAGES OR
LOSS AS A RESULT OF MODIFYING, DISTRIBUTING, OR OTHERWISE USING
MATPLOTLIB , OR ANY DERIVATIVE THEREOF, EVEN IF ADVISED OF
THE POSSIBILITY THEREOF.

6. This License Agreement will automatically terminate upon a material
breach of its terms and conditions.

7. Nothing in this License Agreement shall be deemed to create any
relationship of agency, partnership, or joint venture between MDT and
Licensee.  This License Agreement does not grant permission to use MDT
trademarks or trade name in a trademark sense to endorse or promote
products or services of Licensee, or any third party.

8. By copying, installing or otherwise using matplotlib ,
Licensee agrees to be bound by the terms and conditions of this License
Agreement.

License agreement for matplotlib versions prior to 1.3.0
========================================================

1. This LICENSE AGREEMENT is between John D. Hunter ("JDH"), and the
Individual or Organization ("Licensee") accessing and otherwise using
matplotlib software in source or binary form and its associated
documentation.

2. Subject to the terms and conditions of this License Agreement, JDH
hereby grants Licensee a nonexclusive, royalty-free, world-wide license
to reproduce, analyze, test, perform and/or display publicly, prepare
derivative works, distribute, and otherwise use matplotlib
alone or in any derivative version, provided, however, that JDH's
License Agreement and JDH's notice of copyright, i.e., "Copyright (c)
2002-2011 John D. Hunter; All Rights Reserved" are retained in
matplotlib  alone or in any derivative version prepared by
Licensee.

3. In the event Licensee prepares a derivative work that is based on or
incorporates matplotlib  or any part thereof, and wants to
make the derivative work available to others as provided herein, then
Licensee hereby agrees to include in any such work a brief summary of
the changes made to matplotlib.

4. JDH is making matplotlib  available to Licensee on an "AS
IS" basis.  JDH MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR
IMPLIED.  BY WAY OF EXAMPLE, BUT NOT LIMITATION, JDH MAKES NO AND
DISCLAIMS ANY REPRESENTATION OR WARRANTY OF MERCHANTABILITY OR FITNESS
FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF MATPLOTLIB
WILL NOT INFRINGE ANY THIRD PARTY RIGHTS.

5. JDH SHALL NOT BE LIABLE TO LICENSEE OR ANY OTHER USERS OF MATPLOTLIB
 FOR ANY INCIDENTAL, SPECIAL, OR CONSEQUENTIAL DAMAGES OR
LOSS AS A RESULT OF MODIFYING, DISTRIBUTING, OR OTHERWISE USING
MATPLOTLIB , OR ANY DERIVATIVE THEREOF, EVEN IF ADVISED OF
THE POSSIBILITY THEREOF.

6. This License Agreement will automatically terminate upon a material
breach of its terms and conditions.

7. Nothing in this License Agreement shall be deemed to create any
relationship of agency, partnership, or joint venture between JDH and
Licensee.  This License Agreement does not grant permission to use JDH
trademarks or trade name in a trademark sense to endorse or promote
products or services of Licensee, or any third party.

8. By copying, installing or otherwise using matplotlib,
Licensee agrees to be bound by the terms and conditions of this License
Agreement.
```
