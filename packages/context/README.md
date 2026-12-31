# Context

Shows what a model's context is made of, for a harness's `/context` command: the conversation, each skill, each tool, each instructions file and the
harness's own words, with about how many tokens each takes.

```
About 11,296 of 100,000 tokens (11%).
Skills                                     7,139    7%
  23 global, from ~/.agents/skills         4,800    4%
  13 global, from ~/.claude/skills         2,272    2%
Tools                                      3,108    3%
  11 built in                              2,027    2%
  1 MCP server ailang                      1,081    1%
```

The total is what the model's provider counted. The parts share it by their length, so they are estimates. Hidden reasoning is in the total and not shown by itself.
[AGENT.md](AGENT.md) has the interface.

```sh
ailang install sunholo/context
```
