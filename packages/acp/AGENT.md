# sunholo/acp

`sunholo/acp/serve` runs the connection. `sunholo/acp/message` is pure, and has the messages.

```ailang
import pkg/sunholo/acp/message (Broke, Choice, Ending, Finished, Said, Update, Wish, mcpFile)
import pkg/sunholo/acp/serve (serve)

-- A session: `w.cwd` is its folder, and `w.servers` are the client's MCP servers. The answer is its id.
func create(w: Wish) -> Result[string, string] ! {FS} = Ok("s1")

-- Gives what was said before, as [PersonSaid("..."), Said("...")].
func reopen(id: string, w: Wish) -> Result[[Update], string] ! {FS} = Err("there is no session ${id}")

func close(id: string) -> () ! {FS} = ()

func chose(session: string, question: string, c: Choice) -> () ! {FS} = ()

export func main() -> () ! {IO, FS, Process, Stream} = serve({ name: "mine", title: "Mine", version: "0.1.0" }, {
  create: create, reopen: reopen, close: close, chose: chose,
  turn: \id w text. { command: "sh", args: ["-c", "cd \"$1\" && shift && exec \"$@\"", "sh", w.cwd, "mine", "--json", "--session", id, "--", text] },
  start: \w. 0,
  hear: \n line. (n + 1, [Said(line)]),
  finish: \n code. ([], if code == 0 then Finished else Broke("it ended with code ${show(code)}"))
})
```

- **Give `create`, `reopen`, `close` and `chose` the same effects**, as named functions with the effects in their types. AILANG doesn't join different ones
  in a record, and says `incompatible closed rows` if they differ. The other four are pure.
- **Ask with `Permission`** from `hear`, and hold the turn's program until `chose` has the answer, for example with `sunholo/permissions/relay`.
  Stopping a turn withdraws its questions, so `chose` isn't called for them.
- **A turn is a program**, usually your harness again with one message and a flag that makes it print events. So the client is heard while the model
  works, and `session/cancel` stops the program and all it started.
- **Print nothing else to standard output.** Only the protocol may be there. Use standard error for anything you want to log.
- **`hear` gets one line at a time**, with what it returned for the line before. Tell a tool call with `CallStarted`, add to it with `CallMore`, and
  end it with `CallEnded`. A file change is `Change`, with an absolute path.
- **The id in `reopen` comes from the client.** Check it before you make a path of it.
- **The client's MCP servers may hold secrets.** `mcpFile(w.servers)` is a config file for `sunholo/mcp_servers`. Write it where only the user can read
  it, and remove it in `close`. `close` is also called for each open session when the client goes, but not if your process is killed.
- `serve` returns when the client has gone and the turns it started have ended.
- `sessionCapabilities` offers `resume` and `close`, and `loadSession` is on. Pictures, sound, and the client's own files and
  terminals are not supported yet.

`serve` needs `IO`, `Stream` and `Process`, and the capabilities of your functions. The run needs `--stream-idle-timeout` and
`--stream-max-duration`; a connection outlives both, but a turn that prints nothing for that long keeps going too.
