# sunholo/life

Toroidal Conway's Game of Life (B3/S23). Every exported module is pure. Only the `life`
command uses IO and Env.

## Modules

- `sunholo/life/grid`: `Grid` is `{ width, height, stride, words }`. Build it with `empty(w, h)`, which
  returns `Err` below 3 by 3 or above 100000 a side. `paint`, `toggle` and `get` wrap their
  coordinates. `soup(g, seed, oneIn)` is a deterministic random fill. `same` compares boards
  (`Array` has no `==`). `digest` is a hash for golden tests.
- `sunholo/life/packed`: `step`, `run`. Use this one.
- `sunholo/life/reference`: `run`, and `stepCells`/`runCells` on an unpacked `Array[int]`. Use it to check others.
- `sunholo/life/kernel`: `rule` (scalar), `nextLane` (bit-sliced), `laneMatchesRule` (the proof obligation).
- `sunholo/life/rle`: `parse` returns cells relative to the pattern's corner; `encode` writes a whole board.
  The header's rule is not read: every pattern runs as B3/S23.
- `sunholo/life/patterns`: `catalogue`, `lookup`, `place`, `placeCentred`.
- `sunholo/life/render`: `plain` (`#` and `.`), `halfBlocks` (two rows per line of text).

## Invariants

- Bits above a row's width are always zero. Build grids through `empty`, `paint` and `toggle`;
  a hand-made record that breaks this gives wrong answers.
- `run` with zero or fewer generations returns the board unchanged.

## Validate

    ailang verify kernel.ail
    ailang verify grid.ail
    ailang test --strict-bytecode engines_test.ail
    ailang pkg quality --strict .

Z3 proves the rule for one lane. That lanes do not affect each other follows from `nextLane`
using only `&`, `^`, `|`; the shifts are in `packed` and are covered by tests, not proof.
Some generated property cases for multi-argument contracts are reported as skipped because
random inputs rarely meet `requires`. Those contracts are proved by Z3.

The full-screen player needs a real terminal on macOS or Linux; elsewhere use `life print`.
