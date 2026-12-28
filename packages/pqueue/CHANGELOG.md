# Changelog

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/pqueue/heap`: Pure pairing min-heap `PQueue[a]` with `(priority: float, value: a)` entries and O(1) `size`: `empty`, `isEmpty`, `size`, `push`, `peek`, `pop`, `merge`, `fromList`, `toSortedList`, `popK`.
- Unit tests (incl. ties, negatives, merges, `popK`) and property tests for sort order, size conservation, and merge commutativity of multisets.
