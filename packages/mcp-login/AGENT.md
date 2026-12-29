# sunholo/mcp_login

## Modules

- `sunholo/mcp_login/login`: `signIn`, `finish`, `bearer`, `signOut`, `signedIn`; type `Site`.
- `sunholo/mcp_login/rules` (pure): what the spec makes a client check, and the messages.

```ailang
import pkg/sunholo/mcp_login/login (Site, bearer, finish, signIn)

let site: Site = { dir: "${home}/.my-agent/logins", url: "https://example.com/mcp", name: "My agent", page: "", client: "", secret: "", port: 0 }
signIn(site, "ailang", 300, \address. println(address))   -- Ok(true): signed in. Ok(false): nobody answered yet
finish(site, "http://127.0.0.1:41234/callback?code=...")   -- ends it with a pasted address, within 15 minutes
bearer(site.dir, site.url, "")                             -- Ok(Some(token)), Ok(None) if nobody is signed in, Err(why) for now
```

Run with `--caps IO,FS,Process,Clock,Net,Rand`, `sh` in `--process-allowlist`, and a `--process-timeout` over the seconds you wait. For a
server on this machine add `--net-allow-http --net-allow-localhost`.

## Rules

- **Ask for the token before each request, and don't keep it.** After a 401 pass it as the last argument of `bearer`: you get another, or `None`.
- **Send a token only to `site.url`.** Never print it, or put it in a command line.
- **`signIn` waits.** With 0 seconds it only gives the address, and opens no browser. Do that when `SSH_CONNECTION` is set.
- **Show the address in one piece**, or it can't be clicked or copied.
- `page` is an https address with your client's description; see `docs/client.json` in Oh My AILANG for one. Without it, or with a service that
  doesn't take one, the program is registered on the spot.
- `BROWSER` names the program that opens the address. Without it that is `open` or `xdg-open`.
- `signOut` forgets the login on this machine. It doesn't tell the service.

It doesn't ask for more rights in the middle of a job (`insufficient_scope`), and has no `private_key_jwt`.
