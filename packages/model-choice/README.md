# Model choice for AILANG agents

Lets a person say `haiku` instead of `claude-haiku-5-5`, keep a list of their own, and have a key fetched only when a model needs it.

They write a file such as `~/.my-agent/models`:

```
model deep gpt-6-luna high
key ANTHROPIC_API_KEY op read -n "op://Vault/Item/credential"
```

[AGENT.md](AGENT.md) has the interface and the rules. [`harness_starter`](../harness-starter) is a small complete example.

```sh
ailang install sunholo/model_choice
```

`harness-tests/run model-choice` in the repository tests it with real files and commands.
