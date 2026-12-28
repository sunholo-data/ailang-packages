# Changelog

## 0.3.0

- `login`, `finish` and `logout` in `pool`, with `sunholo/mcp_login`, and `signin` with the commands `/login` and `/logout` for any harness.
- `oauth` in a server's settings: `clientId`, `clientSecret` and `callbackPort`.
- Breaking: `Place` has `page`, `Address` has `own`, and signing in needs `Rand`.

## 0.2.0

Needs AILANG 1.7.0, for its event loop that carries state.

- What a server says waits in the event loop now, not in shared memory. `SharedMem` is still needed, to keep servers open between calls.

## 0.1.0

First release: local servers over stdin and stdout, remote servers over HTTP, saved tool lists, and one tool for a server that has many.
