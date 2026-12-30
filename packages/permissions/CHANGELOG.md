# Changelog

## 0.3.0

- In a chain of commands the person can allow each program by itself: all of git, say, and not `head`.
- Breaking: an `Offer` has a `group`, the program it is for, and `Always` has a list of offers.

## 0.2.0

- "Always" can be less exact than the one command, and last for a project or everywhere. `allowed` decides what a permission covers, and `command` which programs a shell command runs.
- `others` reads the person's rules for Claude Code and Codex.
- Breaking: `question` returns `Go`, `Refuse` or `Put`; `Rules.granted` is now `known`; `Question` has `offers`; `Always` says which offer and for how long.

## 0.1.0

First release: what to ask the person about, where a path really leads, and waiting for the answer.
