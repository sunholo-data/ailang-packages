# sunholo/special_math

Pure special mathematical functions built on Core-1 `std/math.{lgamma, erf, erfc, isInf, isFinite, copysign}`. Zero external package dependencies and zero effects (`[effects] max = []`).

## Modules

- `sunholo/special_math/gamma` — `clampUnit`, `gamma`, `lbeta`, `beta`, `logFactorial`, `logChoose`, `incGammaP`, `incGammaQ`, `incBeta`.
- `sunholo/special_math/incomplete` — `incGammaP`, `incGammaQ`, `incBeta`; `gamma` passes its three functions through to these.
- `sunholo/special_math/bessel` — `besselAbs`, `besselJ0`, `besselJ1`.
- `sunholo/special_math/normal` — `clampProb`, `normalCdf`, `normalInvCdf`, `erfInv`.

## Signatures & Conventions

### `sunholo/special_math/gamma`

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `clampUnit` | `(float) -> float` | Clamps to `[0.0, 1.0]` |
| `gamma` | `(float) -> float` | Exact for integers `1..21`, `exp(lgamma(x))` for `x > 0`, Euler reflection with range reduction for negative non-integers, `NaN` at non-positive integer poles |
| `lbeta` | `(float, float) -> float` | `lgamma(a) + lgamma(b) - lgamma(a + b)` for `a, b > 0` |
| `beta` | `(float, float) -> float` | `exp(lbeta(a, b))` for `a, b > 0` |
| `logFactorial` | `(int) -> float` | `lgamma(n + 1)` for `n >= 0`, `NaN` for `n < 0` |
| `logChoose` | `(int, int) -> float` | `NaN` for `n < 0`, `-Inf` for `k < 0` or `k > n` |
| `incGammaP` | `(float, float) -> float` | Regularized lower incomplete gamma `P(a, x)` (ported from Cephes) |
| `incGammaQ` | `(float, float) -> float` | Regularized upper incomplete gamma `Q(a, x) = 1 - P(a, x)` (ported from Cephes; accurate in the right tail) |
| `incBeta` | `(float, float, float) -> float` | Regularized incomplete beta `I_x(a, b)` — argument order `(a, b, x)` as in `scipy.special.betainc` (ported from Cephes) |

### `sunholo/special_math/bessel`

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `besselAbs` | `(float) -> float` | Non-negative magnitude helper |
| `besselJ0` | `(float) -> float` | Series (`|x| <= 2`), Miller backward recurrence (`2 < |x| <= 30`), Hankel asymptotic (`|x| > 30`) |
| `besselJ1` | `(float) -> float` | Same hybrid algorithm, odd symmetry `J1(-x) == -J1(x)` |

### `sunholo/special_math/normal`

| Symbol | Signature | Notes |
|--------|-----------|-------|
| `clampProb` | `(float) -> float` | Clamps to `[0.0, 1.0]` |
| `normalCdf` | `(float) -> float` | `0.5 * erfc(-x / sqrt(2))` — preserves relative accuracy in extreme left tails |
| `normalInvCdf` | `(float) -> float` | Acklam rational approximation + 2 Halley polish steps |
| `erfInv` | `(float) -> float` | Central region via `normalInvCdf` + Halley on `erf`; tail region (`|y| > 0.7`) via `erfc` + Halley |

## Effects & Limitations

- `[effects] max = []`: 100% pure (`! {}`).
- Requires AILANG `>=1.7.0` (Core-1 `std/math`: `isInf`, `isFinite`, `copysign`, `lgamma`, `erf`, `erfc`).
- Relative error against 35-digit values: about 1e-13 for parameters up to 100, 4e-11 up to 1e4, 1e-9 for `incBeta` at 1e6.
- `gamma(-175.5)` is near subnormal float64 precision (`~2e-319`), tested with relative tolerance `1e-3`.

## Validation

```bash
ailang check --package .
ailang check --strict-bytecode gamma.ail
ailang check --strict-bytecode bessel.ail
ailang check --strict-bytecode normal.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
ailang disasm gamma.ail
ailang disasm bessel.ail
ailang disasm normal.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Cephes Math Library](https://www.netlib.org/cephes/) 2.8, as kept in SciPy 1.18.1 (xsf) | ported from | incomplete.ail: incomplete gamma and beta functions and their helpers; changes are listed at the top of the file | Stephen L. Moshier | [BSD-3-Clause](https://github.com/scipy/xsf/blob/main/LICENSES_bundled.txt) |
| [SciPy](https://github.com/scipy/scipy) 1.18.1 (xsf) | ported from | incomplete.ail: SciPy's additions to Cephes, the uniform asymptotic series with its coefficients and the small-argument series | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [Boost.Math](https://github.com/boostorg/math) as kept in SciPy 1.18.1 (xsf) | ported from | incomplete.ail: Lanczos coefficients | John Maddock | [BSL-1.0](https://www.boost.org/LICENSE_1_0.txt) |
| [Inverse normal algorithm](https://web.archive.org/web/20151030215612/http://home.online.no/~pjacklam/notes/invnorm/) | close to | Inverse normal coefficients, break point and refinement step | Peter John Acklam | [free for any purpose, credit requested](https://web.archive.org/web/20151030215612/http://home.online.no/~pjacklam/notes/invnorm/) |
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | Function scope and betainc argument order | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |

Publications and standards:

- Abramowitz, M. and Stegun, I. A. (1964). Handbook of Mathematical Functions. National Bureau of Standards. — Bessel function expansions 9.2.5-9.2.10.

Expected values in the tests: the Python 3.14.5 `math` module and the writing agent's own 60-digit decimal code; SciPy 1.18.1, run for `incomplete_test.ail`.

AI agents wrote this code. `incomplete.ail` was ported with the Cephes and SciPy source open. For the rest, the saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/special-math) holds the same list for programs.

## Third-party notices

The package as a whole is under Apache-2.0; `incomplete.ail` contains code under the licences below.

### Cephes

```text
Name: Cephes
Files: include/xsf/cephes/*
License: BSD-3-Clause
  Distributed under 3-clause BSD license with permission from the author,
  see https://lists.debian.org/debian-legal/2004/12/msg00295.html

  Cephes Math Library Release 2.8:  June, 2000
  Copyright 1984, 1995, 2000 by Stephen L. Moshier

  This software is derived from the Cephes Math Library and is
  incorporated herein by permission of the author.

  All rights reserved.

  Redistribution and use in source and binary forms, with or without
  modification, are permitted provided that the following conditions are met:
      * Redistributions of source code must retain the above copyright
        notice, this list of conditions and the following disclaimer.
      * Redistributions in binary form must reproduce the above copyright
        notice, this list of conditions and the following disclaimer in the
        documentation and/or other materials provided with the distribution.
      * Neither the name of the <organization> nor the
        names of its contributors may be used to endorse or promote products
        derived from this software without specific prior written permission.

  THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
  ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
  WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
  DISCLAIMED. IN NO EVENT SHALL <COPYRIGHT HOLDER> BE LIABLE FOR ANY
  DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
  (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
  LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
  (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
  SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

### SciPy (xsf)

```text
BSD 3-Clause License

Copyright (c) 2024, SciPy

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

### SciPy

```text
Copyright (c) 2001-2002 Enthought, Inc. 2003, SciPy Developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above
   copyright notice, this list of conditions and the following
   disclaimer in the documentation and/or other materials provided
   with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived
   from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

### Boost.Math

(C) Copyright John Maddock 2006.

```text
Boost Software License - Version 1.0 - August 17th, 2003

Permission is hereby granted, free of charge, to any person or organization
obtaining a copy of the software and accompanying documentation covered by
this license (the "Software") to use, reproduce, display, distribute,
execute, and transmit the Software, and to prepare derivative works of the
Software, and to permit third-parties to whom the Software is furnished to
do so, all subject to the following:

The copyright notices in the Software and this entire statement, including
the above license grant, this restriction and the following disclaimer,
must be included in all copies of the Software, in whole or in part, and
all derivative works of the Software, unless such copies or derivative
works are solely in the form of machine-executable object code generated by
a source language processor.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE, TITLE AND NON-INFRINGEMENT. IN NO EVENT
SHALL THE COPYRIGHT HOLDERS OR ANYONE DISTRIBUTING THE SOFTWARE BE LIABLE
FOR ANY DAMAGES OR OTHER LIABILITY, WHETHER IN CONTRACT, TORT OR OTHERWISE,
ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
DEALINGS IN THE SOFTWARE.
```
