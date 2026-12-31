# Changelog

## 0.3.0

- `own`: tools the model writes without asking, held to limits the person agreed to beforehand. AILANG enforces them with
  `ailang run --policy`. These tools can't be hooks or commands, or take the name of another tool.
- `load`: `compilerIn`, which runs `ailang` in a folder.

## 0.2.1

- A folder of extensions that can't be read counts as empty. Before, it ended the harness.
- Uses `coding_tools` 0.2.1.

## 0.2.0

Security fix. Extensions got every environment variable except those in `hidden`, so a key nobody had thought of could be read.

- **Breaking:** `Host.hidden` is now `Host.keep`: the variables extensions do get, besides the base ones (`PATH`, `HOME`, the language and so on:
  `baseNames()` in `sunholo/worker_rpc/env`). They get no others. A variable that is not kept is now not set, rather than empty.
- Needs AILANG 1.7.0, for `sunholo/worker_rpc`.

## 0.1.0

First release, taken from the coding agent Oh My AILANG.

- `load`: reads a folder of extensions, with the compiler as the judge of each.
- `run`: calls tools and hooks.
- `hook` and `guide`: the hooks a harness can support, and what to tell the model. Pure.
- `file`: a function's type to a tool's schema. Pure.
