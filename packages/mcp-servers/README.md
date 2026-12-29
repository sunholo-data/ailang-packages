# MCP servers for AILANG agents

Gives a harness the tools of [MCP](https://modelcontextprotocol.io) servers, from the same `mcp.json` that other agents use. Local servers
are started when one of their tools is first called; remote ones are called over HTTP. [AGENT.md](AGENT.md) has the interface.
[`harness_starter`](../harness-starter) and [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) use it.

```sh
ailang install sunholo/mcp_servers
```

To call one remote server from a program that is not an agent, [`mcp_client`](../mcp-client) is enough.

`ailang()` is a server any harness can come with: AILANG's documentation, examples and standard library. Give `extra` your `mcp.json` files and
`[ailang()]`, and use what it returns beside the servers `read` found. The person turns it off with `"ailang": { "enabled": false }`.
