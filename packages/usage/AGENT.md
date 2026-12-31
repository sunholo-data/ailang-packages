# sunholo/usage

`folder` reads files (`FS`). The rest is pure.

```ailang
import pkg/sunholo/usage/folder (read)
import pkg/sunholo/usage/prices (known, parse)
import pkg/sunholo/usage/report (Model, between, table, total, totals)

let found = read("${home}/.my-agent/sessions", "ann")          -- { uses, unread }: every model call, helpers included
let prices = parse("${myPrices}\n${known()}")                  -- { prices, wrong }: your own list goes first
let uses = between("2026-12-01", "", "Europe/Copenhagen", found.uses)   -- days, both ends included; "" is open
let lines = table(Model, totals(Model, "Europe/Copenhagen", prices.prices, uses), total("All", prices.prices, uses))
```

- **What it reads:** files of `sunholo/sessions` in the folder and below it. Each model call is a line that the harness wrote with
  `note(path, "usage", ...)`: `{"in": 100, "cached": 60, "thinking": 4, "out": 6}`. `in` includes `cached`, and `out` leaves out `thinking`.
- **A price list** has one line for each model: its name, then dollars for a million tokens of input, cached input and output. `NAME>100000`
  is for calls that send more than that. A name may start or end with `*`. The first name that fits counts. Tell the person about `wrong` lines.
- **`known`** has the standard prices of a few models on 2026-12-30. Prices change, and yours may differ.
- **A cost is an estimate.** Some providers charge a quarter more for input they store in their cache. That is counted as plain input. Replies stopped
  part-way are billed, but the provider doesn't say for how much, so they are not counted.
- **`unpriced`** says how many calls of a `Total` its `cost` leaves out. `money` shows `?` or a `+` for them.
- **Copies count once.** `rewind` in `sessions` copies a conversation up to a message. A call with the same time and tokens in a second file is left out.
  Files from `sessions` before 0.3.0 have no time on each line: they count from when the conversation began, and copies can't be told apart.
- `user` is only a name you give to a folder's calls. Put the lists of several people together, and use `User`.
