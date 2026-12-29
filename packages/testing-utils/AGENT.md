# sunholo/testing_utils

## When to use this package
Pure test assertion helpers (`[effects] max = []`) returning `Result[string, string]` — `"PASS: <context>"` on success, `"FAIL: <context> — <detail>"` on failure.

## Quick start
```ailang
import pkg/sunholo/testing_utils/assertions (
  assertEqual, assertEqualInt, assertContains, assertOk, assertErr,
  passed, assertTrue, assertApprox, assertApproxWith, assertListEq,
  assertDiff, normalizeLineEndings, assertGolden, assertGoldenExact
)

test "greeting" {
  passed(assertEqual("hello", greet(), "greeting field")) &&
  passed(assertListEq([1, 2, 3], sorted(), "sorted values")) &&
  passed(assertApprox(3.14159265, computed(), 1.0e-9, 1.0e-12)) &&
  passed(assertGolden(fixtureText, render(), "golden snapshot"))
}
```

A `test` block needs a `bool` and the assertions return a `Result`, so wrap each one in `passed`. The first failure stops the test and `ailang test` prints its message:

```
✗ greeting
    evaluation error: RT010: unreachable code reached: FAIL: greeting field — expected hello but got helo
```

`std/result.isOk` also gives a `bool`, but the message is lost.

## Exported functions (`sunholo/testing_utils/assertions`)

| Function | Signature | Description |
|----------|-----------|-------------|
| `passed` | `(Result[string, string]) -> bool` | For a `test` block: `true`, or stops with the message |
| `assertEqual` | `(string, string, string) -> Result[string, string]` | String equality |
| `assertEqualInt` | `(int, int, string) -> Result[string, string]` | Integer equality |
| `assertContains` | `(string, string, string) -> Result[string, string]` | Substring check |
| `assertOk` | `(Result[string, string], string) -> Result[string, string]` | Result is `Ok` |
| `assertErr` | `(Result[string, string], string) -> Result[string, string]` | Result is `Err` |
| `assertTrue` | `(bool, string) -> Result[string, string]` | Boolean is `true` |
| `assertApprox` | `(float, float, float, float) -> Result[string, string]` | Float tolerance check (`expected, actual, relTol, absTol`) |
| `assertApproxWith` | `(float, float, float, float, string) -> Result[string, string]` | Float tolerance check with custom context |
| `assertListEq` | `[a]([a], [a], string) -> Result[string, string]` | List equality with length / first mismatch index |
| `assertDiff` | `(string, string, string) -> Result[string, string]` | String equality with numbered line-by-line diff |
| `normalizeLineEndings` | `(string) -> string` | Normalize CRLF/CR to LF |
| `assertGolden` | `(string, string, string) -> Result[string, string]` | Golden compare (LF-normalized, ignores one trailing newline) |
| `assertGoldenExact` | `(string, string, string) -> Result[string, string]` | Golden compare (LF-normalized, trailing newline significant) |

## Semantics
- `assertApprox` uses Python `math.isclose` tolerance: `|expected - actual| <= max(absTol, relTol * max(|expected|, |actual|))`.
- `assertApprox` rejects `NaN` inputs (including `NaN` vs `NaN`) and mismatched infinities; `+Inf == +Inf` and `-Inf == -Inf` pass.
- All functions are 100% pure (`! {}`) and strict-bytecode compatible.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode
ailang test --package .
ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | Meaning of relTol and absTol in assertApprox | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |
| [pytest](https://github.com/pytest-dev/pytest) 9.2.0 | general inspiration | Approximate assertions in general | Holger Krekel and others | [MIT](https://github.com/pytest-dev/pytest/blob/9.2.0/LICENSE) |
| [testthat (R)](https://cran.r-project.org/package=testthat) 3.3.2 | general inspiration | Expectation helpers and stored expected output in general | Hadley Wickham; Posit Software, PBC | [MIT](https://cran.r-project.org/package=testthat) |

Publications and standards:

- Barker, C. (2015). A Function for testing approximate equality. Python Enhancement Proposal PEP 485. <https://peps.python.org/pep-0485/> — Tolerance formula in assertApprox.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote version 0.2.0. Earlier versions are known only from the git history. The saved logs of that version show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/testing-utils) holds the same list for programs.
