# Changelog

## 0.9.0

- A new part, `permissions`: the harness asks before a command runs or a file outside the project changes.
- **Changed:** `--all`, and no flags where nobody can answer, now include it. `--without permissions` makes a harness as before.
- From `harness_starter` 0.23.0.

## 0.8.2

- Makes harnesses like `sunholo/harness_starter` 0.22.2.

## 0.8.1

- With `terminal_ui` 0.6.0, `compaction` 0.2.2, `sessions` 0.2.2 and `model_choice` 0.3.0. From `harness_starter` 0.22.1.

## 0.8.0

- The part `documents` also makes Word, PowerPoint, Excel and OpenDocument files from Markdown, and changes words in a Word file.
- From `harness_starter` 0.22.0.

## 0.7.0

- A new part, `documents`: `read` gives PDF, Office and e-book files as Markdown, and the text in scans and pictures.
- From `harness_starter` 0.21.0.

## 0.6.3

- New harnesses get `coding_tools` 0.2.1, `extensions` 0.3.0 and `skills` 0.1.1: a folder that can't be read no longer ends them.
- With `mcp_servers` 0.7.1.

## 0.6.2

- From `harness_starter` 0.20.2: a new harness no longer needs an override for `a2ui`.

## 0.6.1

- From `harness_starter` 0.20.1: `mcp_servers` 0.7.0.

## 0.6.0

- New harnesses show the cards that MCP servers' tools send.

## 0.5.0

- From `harness_starter` 0.19.0: a harness with the part `mcp` can look things up in AILANG's documentation.

## 0.4.0

- From `harness_starter` 0.18.0: a new harness gives commands, extensions and MCP servers only the environment variables they need, so no keys.
  `NAME_KEEP`, such as `TIDY_KEEP="GH_TOKEN"`, adds more. For a harness you already made, make a new one, or see the changelogs of its packages.

## 0.3.0

- From `harness_starter` 0.17.0: a harness runs on Gemini too.
- Every harness may use the network for a Google sign-in. Without web pages or MCP servers it can reach nothing else there.

## 0.2.0

- From `harness_starter` 0.16.0: a harness with MCP servers has `/login` and `/logout`.

## 0.1.0

- First release: `new-harness` asks what to have, or takes flags, and makes a harness from `harness_starter` 0.15.0.
