# Permissions for AILANG agents

Asks the person before an agent runs a shell command, uses somebody else's tool, or changes a file outside the project. What the harness can hold to
limits by itself goes ahead without a question: files in the project's folder, and tools written in AILANG with effects agreed beforehand.
[AGENT.md](AGENT.md) has the interface.

```sh
ailang install sunholo/permissions
```

"Always" can mean exactly this command or all that begin with `git push`, for this session, this project or everywhere. A chain of commands goes ahead
only if each one is allowed, and the person can allow one of its programs without the others. The person's rules for Claude Code and Codex can count too; their files are only read.

For a harness in a terminal, `terminal` does the asking and remembering; the harness only says what each of its tools does.

It asks; it doesn't confine. A command that the person allows can do whatever their account can.
