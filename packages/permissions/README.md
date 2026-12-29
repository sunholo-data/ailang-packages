# Permissions for AILANG agents

Asks the person before an agent runs a shell command, uses somebody else's tool, or changes a file outside the project. What the harness can hold to
limits by itself goes ahead without a question: files in the project's folder, and tools written in AILANG with effects agreed beforehand.
[AGENT.md](AGENT.md) has the interface.

```sh
ailang install sunholo/permissions
```

It asks; it doesn't confine. A command that the person allows can do whatever their account can.
