# Progress for AILANG

Notices when an agent goes round in circles, and tells it what it has really done so far. A model whose old tool results were left out
can read the same files over and over without knowing. The harness sees every result, so it can tell.

```sh
ailang install sunholo/progress
```

[AGENT.md](AGENT.md) has the interface. [`compaction`](../compaction) is what leaves old results out.
