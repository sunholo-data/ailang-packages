# Changelog

## 0.2.1

- Reading a folder that may not be read gives the model an error. Before, it ended the whole harness.

## 0.2.0

Security fix. Commands the model writes got every environment variable except six model keys. Other keys, such as those for AWS, GitHub or a
database, could be read.

- **Breaking:** `Place.hidden` is now `Place.keep`: the variables commands do get, besides the base ones (`PATH`, `HOME`, the language and so on:
  `baseNames()` in `sunholo/worker_rpc/env`). They get no others.
- New: `buildNames()`, where compilers and package managers find their things, such as `GOPATH` and `JAVA_HOME`. None holds a key.
- **Breaking:** `modelKeys()` is gone, since there is nothing to hide any more.
- Needs AILANG 1.7.0, for `sunholo/worker_rpc`.

## 0.1.1

- Fixed: after `ailangCheck` ran out of time, the harness itself exited as failed when it was done.

## 0.1.0

First release, taken from the coding agent Oh My AILANG.

- `calls`: the tools as the model sees them. Pure.
- `run`: does a call.
- `check`: what to add after a file is saved.
- `text` and `lines`: the two ways to edit, for tools of your own. Pure.
