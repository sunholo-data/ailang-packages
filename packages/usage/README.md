# Usage for AILANG

Counts the tokens an agent used, and about what they cost, by day, month, session, model, folder or user. It reads the
conversations that [`sessions`](../sessions) saved, so there is nothing to switch on beforehand, and no model is asked.

```sh
ailang install sunholo/usage
```

```text
Model       calls  tokens in  of it cached  tokens out     about
gpt-6-luna     41  1,204,310       981,504      22,118   $0.0432
my-model        3     20,400             0         912         ?
All            44  1,224,710       981,504      23,030  $0.0432+
```

A model without a known price gets a `?`, never a zero, and a `+` marks a sum that leaves some calls out.

[AGENT.md](AGENT.md) has the interface.
