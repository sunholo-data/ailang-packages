# Sessions for AILANG

Saves an agent's conversation as it happens, so a run that was stopped can go on later. One file for each conversation, one line
of JSON for each thing that happened.

It keeps the conversation as [`sunholo/compaction`](../compaction) entries, so a long one stays short after resuming too. It also keeps
which model was in use, the steps a provider wants back in its own form, and lines of your own.
[AGENT.md](AGENT.md) has the interface and the rules. [`harness_starter`](../harness-starter) is a small complete example.

```sh
ailang install sunholo/sessions
```

`harness-tests/run sessions` in the repository tests it with real files.
