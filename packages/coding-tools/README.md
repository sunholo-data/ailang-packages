# Coding tools for AILANG

The six tools of a coding agent: `read`, `write`, `edit`, `bash`, `grep` and `glob`.

> [!WARNING]
> They run the model's commands and change files without asking first. Nothing keeps them inside a folder.

- **Two ways to edit.** By exact text, which must occur once. Or by line numbers and a short tag for what the model has read: if the
  file has changed since, the edit moves with its lines, or is refused.
- **A check after each save.** AILANG's compiler and prover are built in. Pass your own linter for other languages.
- **Results stay readable.** Long output keeps its start and end, and errors say what to do next.

[AGENT.md](AGENT.md) has the interface. [`harness_starter`](../harness-starter) is a small complete example.

```sh
ailang install sunholo/coding_tools
```

`harness-tests/run coding-tools` in the repository tests it on real files.
