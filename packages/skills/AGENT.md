# sunholo/skills

## Modules

- `sunholo/skills/folder`: `find`, `open`, `asked`, `named`. Effect: `FS`.
- `sunholo/skills/file` (pure): `catalog`, `tool`, `rows`, `parse`, `body`, `request`, `isName`, and the type `Skill`.

## Use

```ailang
import pkg/sunholo/skills/file as Skills (catalog, tool)
import pkg/sunholo/skills/folder (asked, find, open)

let skills = find(["${home}/.my-agent/skills", "${home}/.claude/skills", ".claude/skills"])
let system = "You are ...${catalog(skills, 600)}"      -- empty if there are none; descriptions are cut at 600 characters
-- Offer Skills.tool() if there are skills. When the model calls it: open(skills, arguments)
-- When the person types /name words: asked(skills, name, words) is the message to send, or None
```

## Rules

- **Order matters.** Of two skills with one name, the first counts. Put the person's own folders before a project's, or a project can
  put its skill in place of theirs.
- **A project's skills are a stranger's words to your model**, as its `AGENTS.md` is. Leave those folders out if you don't want that.
- **Work out the list once for each session.** It is in every request, and changing it makes the provider read everything afresh.

## What it reads

- `FOLDER/NAME/SKILL.md`, one level down. Folders that start with a dot are passed over, and links are followed.
- `name`, or else the folder's name. `description`, on one line or several. A skill with `disable-model-invocation: true` or `hide: true` is
  for the person to call, so the model is not told of it. Other settings are ignored, `allowed-tools` too: this limits nothing.
- `$ARGUMENTS` in the instructions becomes what the person typed after the name. Commands written into a skill for Claude Code to run
  first (`` !`command` ``) are not run; the model sees them as text.
