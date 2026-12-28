# Changelog

## 0.1.0

- Initial Layer 1 pure leaf release (`[effects] max = []`, zero external package dependencies).
- `sunholo/deque/deque`: Pure Okasaki banker's double-ended queue `Deque[a]` with explicit `count` and balanced split-on-empty rebalancing: `empty`, `isEmpty`, `size`, `pushFront`, `pushBack`, `peekFront`, `peekBack`, `popFront`, `popBack`, `fromList`, `toList`, `reverse`, `takeFront`, `takeBack`.
- Unit tests and property tests proving equivalence with list operations, reverse involution, and size invariants.
