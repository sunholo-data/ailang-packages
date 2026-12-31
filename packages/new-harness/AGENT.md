# sunholo/new_harness

## Modules

- `sunholo/new_harness/cli` (`IO`, `FS`, `Process`): `start(args, ailang) -> int`, the command, for a program that offers it too; `wanted(args)`, pure.
- `sunholo/new_harness/make` (`FS`, `Process`): `make(dir, plan, ailang) -> Result[(), string]`.
- `sunholo/new_harness/plan` (pure): `parts`, `partIds`, `badName`, `files`, `render`; types `Part`, `Plan`, `File`.

## Use

```ailang
import pkg/sunholo/new_harness/make (make)

make("tidy", { name: "tidy", about: "You tidy folders.", parts: ["undo", "todo"] }, "ailang")
```

From a command line: `new-harness NAME --only undo,todo --about "You tidy folders."`. `--without` and `--all` are the others. It asks only when it
has a keyboard and no parts were given. Without a keyboard and without flags, the harness has every part.

## Rules

- **It never writes into a folder that has something in it.** `Err` says why, in words for a person.
- `make` runs `sh`, and `ailang lock` and `ailang check` through it. The first needs the network. If the check fails, the files stay.
- `name` becomes a command, `~/.NAME` and the start of its environment variables: `TIDY_MODEL`, `TIDY_CONTEXT`. Ask `badName` first.
- `about` replaces the first sentence of the system message. It is put in as it is, quoted.

## Changing it

`template.ail` is made from `harness_starter/main.ail` by `harness-tests/mark`, which puts marks round what belongs to a part: `⟦web:text⟧` is there with
the part, `⟦!web:text⟧` without it. After a change to the starter or a new version of a package, run that again; it stops if a mark no longer
fits. `harness-tests/run new-harness` fails until that is done.
