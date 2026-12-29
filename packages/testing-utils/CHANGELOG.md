# Changelog

## 0.3.0

- `passed` turns the result of an assertion into the `bool` that a `test` block needs, and shows the assertion's message when it fails.
- `AGENT.md` shows assertions inside a `test` block. The examples before did not work in one.

## 0.2.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.2.0

Added numeric, list, diff, and golden-fixture assertion helpers while keeping `sunholo/testing_utils` 100% pure (`[effects] max = []`):
- `assertApprox(expected, actual, relTol, absTol)` and `assertApproxWith(..., context)` matching Python `math.isclose` tolerance semantics with explicit `NaN` and mismatched-infinity rejection.
- `assertListEq(expected, actual, context)` reporting length mismatch or the first mismatching index and values.
- `assertDiff(expected, actual, context)` reporting numbered line-by-line differences (`-line:` / `+line:`).
- `normalizeLineEndings`, `assertGolden`, and `assertGoldenExact` for cross-platform golden fixture comparisons.
- Added Z3 contracts on exported functions, native tests and property tests (`assertions_test.ail`), and `_smoke.ail`.

## 0.1.2

Builds again on current AILANG. 0.1.1 joined strings with `++`, which AILANG only allows on lists
(`` `++` is for lists only ``), so the package failed to compile on every release since that check
landed. The assertions now build their messages with string interpolation. In `assertEqual` and
`assertContains`, string values now appear without the quotes `show` added.
