# Changelog

## 0.1.0

First release: Conway's Game of Life on a torus.

- `packed`: 60 cells per int, one bit-sliced rule per word. Z3 proves the rule equal to the scalar one.
- `reference`: one cell at a time; the tests require both engines to give the same board.
- `rle`, `patterns`, `render`: standard RLE in and out, eight known patterns, text frames.
- `life`: a full-screen terminal player and editor, plus `life print` for plain text.
