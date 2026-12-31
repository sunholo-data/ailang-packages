# Subagents for AILANG

Lets a model hand parts of a job to helpers that work at the same time. Two parts, usable apart:

- the `task` tool: what the model sees, checking its call, and putting the answers together;
- a pool that runs several commands at once and collects what they print.

A helper is any program that takes a task and prints an answer. Usually it is your harness itself.
[AGENT.md](AGENT.md) has the interface and the rules. [`harness_starter`](../harness-starter) is a small complete example,
and [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) a larger one.

```sh
ailang install sunholo/subagents
```

`harness-tests/run subagents` in the repository tests the pool with real processes. No model is called.
