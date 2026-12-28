# Changelog

## Unreleased

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/deque/deque`: Pure Okasaki banker's double-ended queue `Deque[a]` with explicit `count` and balanced split-on-empty rebalancing: `empty`, `isEmpty`, `size`, `pushFront`, `pushBack`, `peekFront`, `peekBack`, `popFront`, `popBack`, `fromList`, `toList`, `reverse`, `takeFront`, `takeBack`.
- Unit tests and property tests proving equivalence with list operations, reverse involution, and size invariants.
