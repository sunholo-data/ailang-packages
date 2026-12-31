# Changelog

## 0.2.0

Security fix. A command got every environment variable except those in `hidden`, so a key nobody had thought of could be read.

- **Breaking:** `Place.hidden` is now `Place.keep`: the variables a command does get, besides the base ones (`PATH`, `HOME`, the language and so on:
  `baseNames()` in `sunholo/worker_rpc/env`). It gets no others.
- As before, a helper that `call` starts gets everything, since it needs a model key.
- `start` refuses an empty command.
- Needs AILANG 1.7.0, for `sunholo/worker_rpc`.

## 0.1.0

First release, made for the coding agent Oh My AILANG.

- `job`: the tool, its calls, and how jobs are described. Pure.
- `run`: starts, checks, waits for and stops jobs, and says once when each has ended.
