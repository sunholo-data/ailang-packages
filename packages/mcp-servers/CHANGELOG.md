# Changelog

## 0.4.0

Security fix. Local servers got every environment variable except those in `hidden`, so a key nobody had thought of could be read.

- **Breaking:** `Place.hidden` is now `Place.keep`: the variables local servers do get, besides the base ones (`PATH`, `HOME`, the language and so on:
  `baseNames()` in `sunholo/worker_rpc/env`) and those in the server's own `env`. They get no others.
- A server that relied on a variable being there needs it in its settings: `"env": { "GITHUB_TOKEN": "${GITHUB_TOKEN}" }`.

## 0.3.0

- `login`, `finish` and `logout` in `pool`, with `sunholo/mcp_login`, and `signin` with the commands `/login` and `/logout` for any harness.
- `oauth` in a server's settings: `clientId`, `clientSecret` and `callbackPort`.
- Breaking: `Place` has `page`, `Address` has `own`, and signing in needs `Rand`.

## 0.2.0

Needs AILANG 1.7.0, for its event loop that carries state.

- What a server says waits in the event loop now, not in shared memory. `SharedMem` is still needed, to keep servers open between calls.

## 0.1.0

First release: local servers over stdin and stdout, remote servers over HTTP, saved tool lists, and one tool for a server that has many.
