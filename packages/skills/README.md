# Skills for AILANG agents

A skill is a folder with a `SKILL.md`: a name, a description, and instructions for one kind of job. The model sees only the names and
descriptions, and opens a skill when a job matches. This reads the same files as Claude Code and other agents. [AGENT.md](AGENT.md) has
the interface. [`harness_starter`](../harness-starter) and [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) use it.

```sh
ailang install sunholo/skills
```
