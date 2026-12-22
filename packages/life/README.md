# Game of Life for AILANG

`sunholo/life` runs Conway's Game of Life on a board whose edges wrap around.

```sh
ailang pkg install sunholo/life
life                          # full screen
life print glider 40 20 100   # one board as text
```

| Key | Does |
|---|---|
| space | run or pause |
| n | one generation |
| p or Tab | next pattern |
| r | random board |
| c | clear |
| arrows, Enter | move the cursor, flip a cell |
| + / - | faster, slower |
| q or Escape | quit |

New cells are yellow and surviving cells green. The line under the board plots the population.
The full-screen player needs macOS or Linux.

## Two engines

`packed` keeps 60 cells in each int and works out a whole word's next state with bitwise
adders. `reference` counts neighbours one cell at a time. Z3 proves that the bitwise rule
equals the plain rule for every combination of a cell and its eight neighbours, and the
tests check that whole boards match, including widths either side of a 60-bit word.

```ailang
import std/result (Ok, Err)
import std/option (Some, None)
import pkg/sunholo/life/grid (empty, population)
import pkg/sunholo/life/packed (run)
import pkg/sunholo/life/patterns (lookup, placeCentred)
import pkg/sunholo/life/render (plain)
```

Run programs with `--bytecode`: the bytecode VM is many times faster than the evaluator here.
The `life` command already does.
