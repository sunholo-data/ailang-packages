# Show MCP Apps

Some tools of [MCP](https://modelcontextprotocol.io) servers answer with a small web page: a chart to turn, a map, a form. This package shows such an
[app](https://modelcontextprotocol.io/extensions/apps/overview) in the browser, for a harness that has no page of its own.

```sh
ailang install sunholo/mcp_apps
```

- **Shut off.** The app runs in a sandboxed frame of another origin. It can't read the page around it, open windows, or reach any address but the public
  `https` and `wss` ones its server declares. It gets no camera, microphone or location.
- **Its own server only.** It may call the tools that the server leaves open to apps, and read that server's resources.
- **The person decides.** A link is opened only after a click on the page around the app. What the app wants to say comes to your harness as an event,
  to be shown to the person and not sent to the model.
- **Nothing to install.** AILANG's own web server gives the page out, on this machine, at an address nobody can guess.

[`mcp_servers`](../mcp-servers) finds the apps, and Oh My AILANG shows them with this. [AGENT.md](AGENT.md) has the interface.

It has been tested in Chrome with one of the protocol's own examples and with an app that tries to get out.
