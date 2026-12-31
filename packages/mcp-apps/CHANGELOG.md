# Changelog

## 0.1.1

- If another program has the port, the page is served on another one. Before, `run` waited ten seconds and gave up.

## 0.1.0

First release: the host's side of MCP Apps (SEP-1865, version 2026-01-26).

- `app` (pure): the page a tool names, who may call a tool, reading `ui://` pages, and their content security policy.
- `host`: serves one app on this machine in a sandboxed frame of another origin, and relays what it asks to its own MCP server.
- Not yet: a camera, microphone, location or clipboard for apps, downloads, arguments while the model still writes them, and tools that an app offers to the model.
