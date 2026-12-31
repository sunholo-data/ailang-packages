# sunholo/context

Pure. It needs the system prompt, the tools that are offered and a [`compaction`](../compaction) log.

```ailang
import pkg/sunholo/context/parts (counted, ofLog, ofPrompt, ofTools)
import pkg/sunholo/context/table (overview, detail)

let parts = ofLog(log) ++ ofPrompt(system, whereSkillIsFrom) ++ ofTools(tools, \_. "")
overview(counted(parts, log), limit)             -- all groups
detail(counted(parts, log), limit, "skills")     -- one group, item by item; [] if there is no such group
```

- `ofPrompt` looks for the headings `# Extensions`, `# Skills` and `# Instructions from FILE`, in that order, as `extensions/guide` and `skills/file` write the first two. Put
  instructions files last. Without the headings, all of it is the harness's own words.
- The functions you give say where a skill or tool comes from, and `overview` adds up those with the same words. For a tool, "" means built in; MCP servers' tools are told by their names.
- `ofLog` leaves out the system prompt, and shows the conversation as it is sent now, after compaction.
- `limit` is where your harness starts to make room.
- `counted` is a guess of three characters for each token until the log has a count.
