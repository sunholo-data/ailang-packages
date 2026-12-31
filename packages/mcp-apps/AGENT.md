# sunholo/mcp_apps

- `app` (pure): `extension` to tell servers that you show apps, `page` for the app a tool names, `mayCall`, `read` for a `ui://` page, `policy`, `said`.
- `host`: `run` shows one app until its owner ends. Types `Place`, `Shown`, `Event`.

With `sunholo/mcp_servers` 0.7.0, set `apps: true` in its `Place`. An answer of `callWithCards` then may have an `app`:

```ailang
import pkg/sunholo/mcp_apps/app (read)
import pkg/sunholo/mcp_apps/host (Called, Context, Ready, Said, run)

-- In a process of its own, since `run` goes on for as long as the app is open:
let ask = \method params. request(place, server, method, params)      -- request from mcp_servers/pool
match ask("resources/read", jo([kv("uri", js(a.page))])) {
  Ok(r) => match read(a.page, r) {
    Ok(app) => run({ ailang: "ailang", dir: "${home}/.my-agent/apps", owner: harnessPid, client: "My agent" },
      { server: a.server, tool: a.tool, arguments: a.arguments, result: a.result, mayCall: a.mayCall, app: app }, ask, hear),
    Err(e) => Err(e)
  },
  Err(e) => Err(e)
}
```

`hear` gets `Ready(address)` to show the person, `Said(text)`, `Context(text)` and `Called(tool)`.

Run with `--caps FS,Env,Process,Stream,Clock,Net,Rand`, `sh` in `--process-allowlist`, `--net-allow-http --net-allow-localhost`, and a
`--stream-idle-timeout` and `--stream-max-duration` over the time an app may stay open.

## Rules

- **Don't send `Said` to the model by yourself.** The page is a stranger's, and it speaks in the person's name. Put it in the input box, or ask.
- **Tell the model that `Context` is data**, from which app and server, and send only the latest.
- **`mayCall` is the list from the server**: tools whose `visibility` has `app`. `run` refuses the others.
- `dir` must be a folder only the person can read. The address holds a key: don't log it.
- `owner` is the process to end with. An app also ends with the process that runs it.

## How it behaves

- The page is on `http://127.0.0.1:PORT` and the app in a frame on `http://localhost:PORT`, so a browser keeps them apart.
- An address the server declares is let through if it is `https` or `wss` with a public name. Others are named at the top of the page.
- One request at a time. An app waits up to ten minutes for an answer.
- A page that is loaded again starts afresh, with the same arguments and result.
