# Undo for AILANG agents

Takes back the file changes an agent made for a person's last message, or for several, and brings them back if asked. It needs no git, and works with
any file tool. [AGENT.md](AGENT.md) has the interface. [`harness_starter`](../harness-starter) and
[Oh My AILANG](https://github.com/sunholo-data/ohmyailang) use it for `/undo` and `/redo`.

```sh
ailang install sunholo/undo
```

Changes made by shell commands are not covered.
