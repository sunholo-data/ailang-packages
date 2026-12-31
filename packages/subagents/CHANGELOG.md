# Changelog

## 0.3.0

Security fix. A helper was given every environment variable this program had, keys and passwords included, with no way to say otherwise.

- **Breaking:** `Job` has a field `env`: `baseAnd(["OPENAI_API_KEY"])` from `sunholo/worker_rpc/env` for the base variables and a model key, or
  `InheritAll` for everything, as before.
- Unless `env` is `InheritAll`, a helper is started through `sh`, so `--process-allowlist` must name that.

## 0.2.0

Needs AILANG 1.7.0, for its event loop that carries state.

- **Changed:** `runAll(jobs, atOnce, heard)` has no `inbox` any more, and doesn't need `FS`. `heard` gets each line at once, not up to 0.2 s later.

## 0.1.0

First release, made for the coding agent Oh My AILANG.

- `task`: the tool a model calls to hand parts of a job to helpers. Pure.
- `pool.runAll`: runs commands a few at a time, hands over their lines as they come, and returns all their output.
