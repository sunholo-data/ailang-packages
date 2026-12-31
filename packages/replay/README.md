# Replay for AILANG

Try a harness's settings on a conversation that already happened, without a model. It walks through a saved session step by step, makes
room in it by other rules, and shows what they would have done:

```
Limit in tokens                       as it was      100,000      400,000
Largest request, tokens                 117,200      116,159      407,128
Sent in all, tokens                  45,829,897   44,707,351  159,679,635
Read again, no longer in view               53%          41%           9%
```

[AGENT.md](AGENT.md) has the interface. Sessions are logs of [`compaction`](../compaction), as [`sessions`](../sessions) keeps them.

**What it can't show:** what the model would have done differently. Its replies stay as they were.
