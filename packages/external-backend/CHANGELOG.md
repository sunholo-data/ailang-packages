# Changelog — sunholo/external_backend

## 0.3.0

Security fix. A backend was given every environment variable this program had, keys and passwords included.

- **Breaking:** `runJson` gives the backend only the base variables (`PATH`, `HOME`, the language and so on: `baseNames()` in `sunholo/worker_rpc/env`).
- New: `runJsonWith(env, cmd, args)`, for a backend that needs more, such as `baseAnd(["OCR_API_KEY"])`, or `InheritAll` for everything.
- Fixed: the package compiles again. Version 0.2.0 does not with current AILANG, where three kinds of `ProcessError` carry the output so far.
- The backend is started through `sh`, so `--process-allowlist` must name `sh` in place of the backend. With `InheritAll` it is started directly.
- A command with `=` in it, or `-` in front, needs `InheritAll`, and is refused without it.
- Needs AILANG 1.7.0, for `sunholo/worker_rpc`.

## 0.2.0

- `ExecFailed` says what went wrong (see `describeProcessError`), not always "could not execute".
