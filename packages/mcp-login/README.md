# Sign in to MCP servers

Signs in to a remote [MCP](https://modelcontextprotocol.io) server through the person's browser, and gives your program a token that stays
fresh. It follows the [authorization spec](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) of 2026-07-28.

```sh
ailang install sunholo/mcp_login
```

- **On this machine or another.** AILANG's own web server catches the browser's answer. If the browser is elsewhere, as over `ssh`, the
  person pastes the address it ended on.
- **Three ways to say who you are:** a page about your program, registration on the spot, or an id the person got from the service.
- **Careful with what servers say.** PKCE S256 only, https only, and an answer counts only with the right state and issuer.
- **Renewal by one program at a time.** Services end a login when a refresh token is used twice.

For agents, [`mcp_servers`](../mcp-servers) uses this and has the commands `/login` and `/logout`. For the server's side of a login see
[`mcp_oauth`](../mcp-oauth). [AGENT.md](AGENT.md) has the interface.

It has been tested with a strict service of our own. In December 2026 seven public servers described their logins in a way it accepts, but nobody
has signed in to a real one with it yet.
