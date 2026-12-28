# Changelog

## 0.2.0

Needs AILANG 1.7.0, for its event loop that carries state.

- **Changed:** `runAll(jobs, atOnce, heard)` has no `inbox` any more, and doesn't need `FS`. `heard` gets each line at once, not up to 0.2 s later.

## 0.1.0

First release, made for the coding agent Oh My AILANG.

- `task`: the tool a model calls to hand parts of a job to helpers. Pure.
- `pool.runAll`: runs commands a few at a time, hands over their lines as they come, and returns all their output.
