# Changelog

## 0.1.1

- `tui` now handles unknown terminal events (such as `Reply`, added to `std/terminal` after AILANG 1.9.0) without advancing a generation, fixing compilation on AILANG 1.10+ while keeping compatibility with `>=1.3.0`.

## 0.1.0

First release: Conway's Game of Life on a torus.

- `packed`: 60 cells per int, one bit-sliced rule per word. Z3 proves the rule equal to the scalar one.
- `reference`: one cell at a time; the tests require both engines to give the same board.
- `rle`, `patterns`, `render`: standard RLE in and out, eight known patterns, text frames.
- `life`: a full-screen terminal player and editor, plus `life print` for plain text.
