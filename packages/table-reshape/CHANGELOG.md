# Changelog — sunholo/table_reshape

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.
- Uses `sunholo/table_core` 0.1.1.

## 0.1.0

Initial pure Layer 2 release of `sunholo/table_reshape` built on `sunholo/table_core`:

- Pivoting: `pivotLonger` (wide-to-long unpivot with uniform column-type validation), `pivotWider` (long-to-wide pivot preserving first-seen ID and column order, rejecting duplicate `(id, name)` cells and `VNull` keys).
- String column splitting/joining: `separate` (replaces column in-place with split columns, padding short splits with `VNull` and keeping trailing text in the final column), `unite` (combines columns at the first column's position using `formatCell`).
- Missing-value handling: `fillDown` (LOCF), `fillUp` (NOCB), `dropNa`, `replaceNa`.
