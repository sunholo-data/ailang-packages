# Reference checks

Do the packages give right answers? This folder compares the published registry versions
with official test vectors, published test suites and maintained Python libraries.
Results: [RESULTS.md](RESULTS.md); examples of each difference are in `results/`.

```sh
./run.sh
```

It fetches the pinned tools and vectors into `.cache/`, runs every comparison and rewrites
`RESULTS.md`. It needs `uv`, `node` with `npm`, `curl`, `patch` and `shasum`. After the
first download it takes about 20 seconds; on a busy machine use `ONE_AT_A_TIME=1 ./run.sh`,
about a minute. It uses its own copy of the AILANG 1.8.0 release, not the installed one. To test other package versions, change `ailang.toml`, run
`ailang lock`, then `./run.sh`. `before.json` holds the counts of the versions first tested, for
the before and after table.

One group alone, with examples of what differs:

```sh
.cache/venv/bin/python numeric.py -v glm
.cache/venv/bin/python tools.py -v timezone
```

## How it works

Python makes the cases (fixed random seeds) and the reference answers. An AILANG program in
`drivers/` reads the cases as JSON, calls the package and writes its answers. Python compares.
Tolerances were fixed before the first run: a relative error of 1e-9, or 1e-6 for iterative
methods; a few checks state their own. None was widened to make a check pass. Where a package
follows another convention, a second check tests that convention and the first one stays.

## Sources

Nothing below is committed. `run.sh` downloads it, and stops if the contents do not match
`vectors.sha256`.

| Source | Version | Licence |
|---|---|---|
| [Project Wycheproof](https://github.com/C2SP/wycheproof) | commit `cb2308fa` | Apache-2.0 |
| AWS signature test suite, from [botocore](https://github.com/boto/botocore) | 1.45.8 | Apache-2.0 |
| [toml-test](https://github.com/toml-lang/toml-test) | 2.2.0 | MIT |
| [CommonMark examples](https://spec.commonmark.org/0.31.2/) | 0.31.2 | CC BY-SA 4.0 |

`tools.py` holds the short example tables of RFC 3986 section 5.4 and RFC 6570 section 1.2.
Python libraries are pinned in `requirements.txt`.

## What this does not show

- **Cryptography:** right answers and refused forgeries say nothing about timing leaks, how
  keys sit in memory, whether callers reuse a nonce, or the Go code underneath.
- **Random cases** find common mistakes, not every mistake.
- **Shared mistakes:** a reference library can be wrong too. mpmath settles special functions;
  elsewhere there is one reference.
- **Not everything is here:** a few checks are reported to the maintainer separately.
  "Matches" means the listed cases matched.
- **R was not run.** It could settle conventions that Python libraries do not share: AIC and
  BIC in `lm` (is the variance a parameter?), Efron ties in `coxph`, `survfit` intervals, and
  `wilcox.test` with ties.
