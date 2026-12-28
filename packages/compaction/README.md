# Compaction for AILANG

Keeps a long conversation with a model inside its limit. Nothing is deleted: old tool results and replies are only left
out of what is sent. [AGENT.md](AGENT.md) has the interface. [`harness_starter`](../harness-starter) uses it with the
built-in methods, and [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) lets extensions replace them.

```sh
ailang install sunholo/compaction
```
