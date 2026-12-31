# The Agent Client Protocol for AILANG agents

With the [Agent Client Protocol](https://agentclientprotocol.com) an editor or another program can drive your agent: it sends what the person
says, and is told what the agent says and does while it works. This package is the agent's side of version 1, over standard input and output.
[AGENT.md](AGENT.md) has the interface. [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) uses it for `oma --acp`.

```sh
ailang install sunholo/acp
```

You say how to make a session, which command does a turn, and what its lines mean. The package does the rest: the handshake, several sessions at
once, stopping a turn, and the errors.
