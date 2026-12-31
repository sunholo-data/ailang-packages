# sunholo/linalg

Solve linear systems and factor dense matrices built with `sunholo/ndarray`.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/linalg" = { path = "../ailang-packages/packages/linalg" }
"sunholo/ndarray" = { path = "../ailang-packages/packages/ndarray" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/result (Ok)
import std/array (toList)
import pkg/sunholo/ndarray/matrix (fromRows)
import pkg/sunholo/linalg/decomp (solve)

test "solve x + y = 5 and x - y = 1" {
  match fromRows([[1.0, 1.0], [1.0, -1.0]]) {
    Ok(a) => match solve(a, #[5.0, 1.0]) {
      Ok(x) => toList(x) == [3.0, 2.0],
      _ => false
    },
    _ => false
  }
}
```

Use `decomp` for LU, Cholesky, QR and least squares. The `spectral` module
provides `eigenSymmetric`, `svd`, `rank` and `cond`. The `types` module defines
the result records and `LinalgError`, including `SingularMatrix`.

See [AGENT.md](AGENT.md) for the full guide.
