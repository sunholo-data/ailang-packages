# sunholo/filecrm — agent notes

For an agent working in a filecrm repository: read `crm.yaml` first, edit records' YAML
front matter (never the notes' structure), run `check` before committing, and commit with a
message that says what changed and why. Never resolve a merge conflict by picking a side
without the people involved; report it.

A CRM kept as markdown files in git, for people and AI agents.

Each record (an account, a deal, a candidate) is one markdown file: YAML front matter for
the structured fields, free notes below. A `crm.yaml` says what the fields are, how records
are scored, which stages exist and what each stage requires, and how the records appear as
spreadsheet tabs. Git is the history. Any agent that can read files and run a command can
work with it; nothing runs as a server.

People who prefer a spreadsheet keep one: `export` writes the views as `.xlsx` and `import`
reads one back, both through the `sunholo/ailang_parse` package (no external program), and
`import` merges an edited
sheet back cell by cell against the last export, so edits made in the files and in the sheet
since then both survive, and a cell changed on both sides is reported instead of overwritten.

## Use

```
my-crm/
  crm.yaml
  accounts/acme.md
  accounts/globex.md
  log.md
  ailang.toml          # depends on sunholo/filecrm
  crm.ail              # three lines, below
```

```ailang
module mycrm/crm
import pkg/sunholo/filecrm/cli (main as filecrm)
export func main() -> () ! {IO, FS, Env, Clock} = filecrm()
```

```
ailang run --caps IO,FS,Env,Clock crm.ail -- check
ailang run --caps IO,FS,Env,Clock crm.ail -- list --where owner=ann
ailang run --caps IO,FS,Env,Clock crm.ail -- export --xlsx out/register.xlsx
ailang run --caps IO,FS,Env,Clock crm.ail -- import edited.xlsx            # dry run
ailang run --caps IO,FS,Env,Clock crm.ail -- import edited.xlsx --apply
ailang run --caps IO,FS,Env,Clock crm.ail -- sync edited.xlsx --xlsx out/register.xlsx
ailang run --caps IO,FS,Env,Clock crm.ail -- touch acme "Call with Kim" --by ann
```

| Command | Does | Exit |
|---|---|---|
| `check` | validates every record against `crm.yaml` | 1 on any error |
| `list [--where path=value]...` | sorted table of the `list` columns | 0 |
| `export [--md f] [--xlsx f]` | views as markdown tables (default `.filecrm/export.md`) and `.xlsx`, one named tab per view; saves `.filecrm/base.json` as the merge base | 0 |
| `import <xlsx> [--apply]` | three-way merge of an edited sheet; dry run unless `--apply` | 1 on conflicts |
| `sync <xlsx>` | `import --apply`, then `export` | 1 on conflicts |
| `touch <key> <text> [--by who]` | appends `date · key · who · text` to the log | 0 |

## A record

```markdown
---
account: Acme
stage: qualified
owner: ann
scores: {fit: 4, reach: 3}
problem: "Contracts are scanned PDFs nobody can search"
contacts:
  - {name: Kim, role: buyer}
evidence:
  - {date: 2026-12-01, signal: "Kim described the problem on a call", source: "call 1 Dec"}
---

Free notes. Never read or written by filecrm except to keep them.
```

## crm.yaml

```yaml
records: accounts                  # directory of records
log: log.md
key: account                       # the field that names a record
stage:
  field: stage
  order: [lead, qualified, proposal, won]
  side: [lost, paused]             # valid, outside the order
fields:                            # dotted paths; "contacts.role" applies to each item
  account: {required: true}
  owner: {required: true, enum: [ann, bob]}
  scores.fit: {type: int, min: 0, max: 5}
  scores.reach: {type: int, min: 0, max: 5}
  contacts.role: {enum: [buyer, user, sponsor]}
  evidence: {type: list, min_items: 1}
  due: {type: date}
scores:
  priority: {max_input: 5, weights: {scores.fit: 60, scores.reach: 40}}
gates:
  - {from: qualified, require: [problem]}
sort: [-priority]                  # field or score names, "-" descending
list: [priority, account, stage, owner]
views:
  - sheet: Accounts
    columns:
      Account: account             # record field (editable in the sheet)
      Stage: stage
      Priority: "=priority"        # computed score (read-only)
      Latest: "last:evidence.signal"   # last item of a list (read-only)
  - sheet: Contacts
    rows: contacts                 # one row per item of this list
    item_key: name
    columns: {Account: account, Name: .name, Role: .role}   # ".x" = item field
```

**Scores** are `sum(weight × input) / max_input`. With inputs in `0..max_input`, the result
is `0..sum(weights)` (proved). A score with a missing or out-of-range input is empty.

**Gates:** a record at the gate's stage or later must have every `require` field filled.

## Merge rules

For every editable cell, comparing the last export (base), the files now (ours) and the
sheet (theirs):

| ours vs base | theirs vs base | result |
|---|---|---|
| same | same | keep |
| changed | same | keep ours |
| same | changed | take theirs |
| changed | changed, equal | keep (same change) |
| changed | changed, different | **conflict**: reported, nothing applied, exit 1 |

A sheet row with no base row is new (a new record, or a new list item). A base row missing
from the sheet is reported, never deleted. Columns are matched by header, so columns can be
reordered or added; read-only columns are never written back. Spreadsheet numbers (`5.0`)
and date serials are normalised before comparing.

## Limits (0.1)

- **Formatting:** writing a record re-encodes its front matter with `std/yaml`. Values are
  kept, but keys come out quoted and the first write of a hand-written file shows as a
  whole-file diff.
- **Item views** match items by `item_key`; renaming an item in the sheet creates a new one.
- **Cell types:** `.xlsx` cells are written as text (numbers and dates included), as
  `ailang_parse`'s generator does today; they read back correctly, but a spreadsheet will
  not sort them numerically until typed cells land there.
- **Deletions** are never applied from a sheet.
- **Tab names:** tabs are named after the views. A workbook whose tabs carry none of those
  names is matched to the views by position.

## Dependencies and licence

filecrm is Apache-2.0. It depends on `sunholo/ailang_parse` (FSL-1.1-ALv2) for reading and
writing `.xlsx`, and imports only its document types and its xlsx generator and parser
(file access only). Using filecrm as a CRM is not a competing use under the FSL.

## Verification

`ailang verify rules.ail`: range, score-term and scaling bounds, the stage gate, the merge
decision and the exit code are proved by Z3. `merge_test.ail` covers scoring, validation
and every merge case, `sheets_test.ail` the workbook round trip; `_smoke.ail` is the publish probe.
