# Changelog

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: Python 3.14.5 `itertools`, which was run for the main cases; the rest are written by hand.
- No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/iter_ext/iter`: `Step[s, a]`, `windows`, `pairwise`, `scan`, `groupRuns`, `uniqueAdjacent`, `cartesianProduct`, `combinations`, `permutations`, `repeatN`, `cycleTake`, `interleave`, `zipLongest`, `chunkBy`, `flatten1`, `enumerate`, `unfold`, `foldIter`, `stepRange`.
- Frozen Python `itertools` reference oracle tests plus length/combinatorial identity property tests.
