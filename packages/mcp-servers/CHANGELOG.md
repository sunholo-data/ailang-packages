# Changelog

## 0.7.1

- Uses `mcp_apps` 0.1.1, which shows an app on another port if one is taken.

## 0.7.0

Apps. A tool can answer with a small web page (MCP Apps, 2026-01-26), which `sunholo/mcp_apps` shows.

- `callWithCards` also gives `app`: the page's address, and all that is needed to show it. `request` sends what an app asks to its server.
- **Breaking:** `Place` has `apps`: whether your harness shows apps. Servers are told, and may offer other tools for it. `false` is as before.
- **Breaking:** `Tool` has `page`, `Found` has `appTools`, `ToolAnswer` has `app`, and `start` in `pipe` takes capabilities.

## 0.6.0

Cards. A tool can send the person a card as data (A2UI 1.0 over MCP), with a layout that the server keeps apart from it.

- `callWithCards` in `pool` gives the text for the model and the cards. Each has its messages, for a program that draws A2UI, and Markdown.
- `call` no longer gives the model a card's raw data. If a tool sends nothing but a card, the model gets it as text.
- Tools that only a card's buttons may call are not offered to the model.
- **Breaking:** `Tool` has `layouts`.
- Not yet: pressing a card's buttons, changing a card from an earlier answer, and telling a server beforehand that cards can be shown.

## 0.5.0

- `ailang()` in `config`: AILANG's own public server, with its documentation, examples and standard library, and a way to send feedback. It needs no login.
- `extra` in `pool`: servers your harness comes with, less those the person's files name. So they can put another in place of one, or turn it off.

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
