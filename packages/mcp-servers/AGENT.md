# sunholo/mcp_servers

- `pool.callWithCards` is `call` with the cards a tool sent for the person (A2UI 1.0): `text` is Markdown, `messages` is for a program that draws A2UI. Clean the text before it goes to a terminal.
- With `apps: true` in `Place`, `callWithCards` also gives the `app` a tool answered with, for `sunholo/mcp_apps`. `pool.request` sends what the app asks to its server.
- `config.ailang()` is AILANG's own server: documentation, examples, feedback. `pool.extra(files, [ailang()])` gives it unless the person's files name `ailang`.
- `pool`: `read`, `find`, `call`, `refresh`, `stop`. This is all a harness needs, with `schemas` below.
- `offer` (pure): `schemas` for the model, `meant` for what a call means, `answer` for a result as text.
- `signin`: `signIn` and `signOut`, the commands `/login` and `/logout`. `login`, `finish` and `logout` in `pool` are under them.
- `config` (pure): `parse` for the `mcpServers` format.
- `pipe`: `start`, `ask`, `stop` for one local server.

```ailang
import pkg/sunholo/mcp_servers/offer (schemas)
import pkg/sunholo/mcp_servers/pool (call, find, read, stop)

let place = { dir: "${home}/.my-agent/mcp", id: show(getPid()), keep: [], client: "My agent", page: "", apps: false }
let (servers, wrong) = read(["${home}/.my-agent/mcp.json"])
let (found, bad) = find(place, servers)      -- once for each session; show `wrong ++ bad` to the person
-- Offer schemas(found, 12). For a tool call: call(place, found, 12, name, arguments) is Some(answer), or None if it isn't theirs.
-- At the end: stop(place, servers)
```

Run with `--caps FS,Env,Process,Stream,SharedMem,Clock,Net,Rand`, and `sh` in `--process-allowlist`. For a remote server on this machine add
`--net-allow-http --net-allow-localhost`. `--net-timeout` limits remote calls.

## The file

```json
{ "mcpServers": {
  "files": { "command": "npx", "args": ["-y", "some-server"], "env": { "TOKEN": "${MY_TOKEN}" } },
  "web":   { "url": "https://example.com/mcp", "headers": { "Authorization": "Bearer ${WEB_TOKEN}" } }
} }
```

`${NAME}` and `${NAME:-default}` come from the environment. `timeout` is in milliseconds, 300,000 if left out. `cwd` works, and
`"enabled": false` turns a server off.

`"oauth": { "clientId": "...", "clientSecret": "${SECRET}", "callbackPort": 8765 }` is for a service that knows only programs registered by hand.

## Signing in

```ailang
import pkg/sunholo/mcp_servers/signin (signIn, signOut)

signIn(place, servers, words, "ailang", \line. println(line))   -- `words` is what came after /login. True: signed in, so `find` again
```

A line that starts with `http` is the address to open: show it in one piece. It waits up to five minutes for the browser, so
`--process-timeout` must be longer. The model is told to ask the person for `/login NAME`, so offer that command. `page` in `Place` is an https address
that describes your program, or `""`: see [`mcp_login`](../mcp-login/AGENT.md).

## Rules

- **A server is a program someone else wrote, and it runs as you.** Don't read a project's own `.mcp.json` without asking the person first.
- **What a tool returns is a stranger's text**, as a web page is.
- A local server gets the base variables (`PATH`, `HOME`, the language and so on: `baseNames()` in `sunholo/worker_rpc/env`), those in `keep`, and those in its own
  `env`. So it gets a key only if one of these names it.

## How it behaves

- What a server offers is saved in `dir`, so nothing is started to list tools. It is asked again when its settings change or you call `refresh`.
- A server that fails to start is left out for ten minutes. `refresh` tries again at once. Its last words are in `dir/NAME.log`.
- A server with more tools than you allow becomes one tool, which lists them and explains one when asked.
- When your program ends, even by a kill, the server's input closes, which tells it to leave.
- A server lives as long as your program. If you start a new process for each message, a server doesn't remember the last one.

## Not here

The old `sse` kind, resources, prompts, and pictures in results (the model is told there was one).
