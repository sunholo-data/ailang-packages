# sunholo/ndarray

Create dense matrices of floats, transform their shapes and compute matrix
products or row and column statistics.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/ndarray" = { path = "../ailang-packages/packages/ndarray" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/result (Ok)
import pkg/sunholo/ndarray/matrix (fromRows, transpose, toRows)

test "turn two rows into two columns" {
  match fromRows([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]) {
    Ok(m) => toRows(transpose(m)) == [[1.0, 4.0], [2.0, 5.0], [3.0, 6.0]],
    _ => false
  }
}
```

The `matrix` module stores data in row-major order. Use `fromRows` to check
that rows have equal length, `mulElem` for elementwise multiplication and
`matmul` for matrix multiplication. Shape failures return a `ShapeError`.

See [AGENT.md](AGENT.md) for the full guide.
