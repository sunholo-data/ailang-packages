# sunholo/testing_utils

## When to use this package
Pure test assertion helpers (`[effects] max = []`) returning `Result[string, string]` — `"PASS: <context>"` on success, `"FAIL: <context> — <detail>"` on failure.

## Quick start
```ailang
import pkg/sunholo/testing_utils/assertions (
  assertEqual, assertEqualInt, assertContains, assertOk, assertErr,
  assertTrue, assertApprox, assertApproxWith, assertListEq,
  assertDiff, normalizeLineEndings, assertGolden, assertGoldenExact
)

assertEqual("hello", actual, "greeting field")
assertEqualInt(42, computed, "answer")
assertApprox(3.14159265, computed, 1.0e-9, 1.0e-12)
assertListEq([1, 2, 3], actualList, "sorted values")
assertDiff(expectedText, actualText, "rendered output")
assertGolden(fixtureText, actualOutput, "golden snapshot")
```

## Exported functions (`sunholo/testing_utils/assertions`)

| Function | Signature | Description |
|----------|-----------|-------------|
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

## Credits & Inspiration

Pure assertion, tolerance, line-diff, and golden-fixture helpers are inspired by **pytest**, **R testthat**, and **Python `math.isclose` (PEP 485)** tolerance semantics (including `NaN` rejection and matching-infinity handling).

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
