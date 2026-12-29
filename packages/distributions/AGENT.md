# sunholo/distributions

Pure probability distributions built on `sunholo/special_math` and Core-1 `std/math`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/special_math`.

## Modules

- `sunholo/distributions/types` — `ContinuousDist`, `DiscreteDist`, `isValidContinuous`, `isValidDiscrete`.
- `sunholo/distributions/continuous` — `mean`, `variance`, `logPdf`, `pdf`, `cdf`, `sf`, `quantile` for `Normal`, `StudentT`, `Chi2`, `FDist`, `Exponential`, `Gamma` (rate), `Beta`, `Uniform`, `LogNormal`.
- `sunholo/distributions/discrete` — `discreteMean`, `discreteVariance`, `logPmf`, `pmf`, `discreteCdf`, `discreteSf`, `discreteQuantile` for `Binomial`, `Poisson`.

## Conventions

- `Gamma(shape, rate)` uses the **rate** parameterization (`mean = shape / rate`, `var = shape / rate^2`, R `dgamma` convention).
- `Exponential(rate)` uses the **rate** parameterization (`mean = 1 / rate`).
- `discreteCdf` and `discreteSf` use exact `incBeta` / `incGammaQ` / `incGammaP` identities.
- `quantile` uses closed forms for `Normal`, `Exponential`, `Uniform`, `LogNormal` and bisection to full relative precision, in the smaller tail, for `StudentT`, `Chi2`, `FDist`, `Gamma`, `Beta`.

## Effects & Limitations

- `[effects] max = []`: 100% pure (`! {}`).
- Requires AILANG `>=1.7.0`.

## Validation

```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode types.ail
ailang check --strict-bytecode continuous.ail
ailang check --strict-bytecode discrete.ail
ailang test --package .
ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
ailang disasm continuous.ail
ailang disasm discrete.ail
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [SciPy](https://github.com/scipy/scipy) 1.18.1 | interface modelled on | pdf, cdf, sf and quantile functions | SciPy Developers; Enthought, Inc. | [BSD-3-Clause](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) |
| [R](https://www.r-project.org/) 4.6.2 | interface modelled on | The d/p/q families; rate parameter for Gamma | The R Core Team and contributors worldwide | [GPL-2.0-only OR GPL-3.0-only](https://www.r-project.org/Licenses/) |
| [mpmath](https://github.com/mpmath/mpmath) 1.4.1 | answers checked against | Small and extreme quantiles, at 60 digits | Fredrik Johansson and mpmath contributors | [BSD-3-Clause](https://github.com/mpmath/mpmath/blob/1.4.1/LICENSE) |

Expected values in the tests: the Python 3.14.5 `math` module, the writing agent's own decimal code, and mpmath 1.4.1 for small and extreme quantiles. SciPy 1.18.1 was run on about 175 random cases for each function and distribution; R was not run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/distributions) holds the same list for programs.
