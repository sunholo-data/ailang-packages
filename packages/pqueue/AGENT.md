# sunholo/pqueue — Agent Guide

Layer 1 pure pairing min-heap priority queue (`[effects] max = []`, zero external package dependencies).

## Import Paths

```ailang
import pkg/sunholo/pqueue/heap (Entry, Heap, PQueue, empty, isEmpty, size, merge, push, peek, pop, fromList, toSortedList, popK)
```

## Module Signatures

### `sunholo/pqueue/heap`

- `type Entry[a] = { priority: float, value: a }`
- `type Heap[a] = HEmpty | HNode(Entry[a], [Heap[a]])`
- `type PQueue[a] = { count: int, root: Heap[a] }`
- `empty[a]() -> PQueue[a]` — empty min-heap (`count == 0`).
- `isEmpty[a](q: PQueue[a]) -> bool` — `q.count == 0`.
- `size[a](q: PQueue[a]) -> int` — O(1) element count.
- `merge[a](a: PQueue[a], b: PQueue[a]) -> PQueue[a]` — O(1) pairing merge.
- `push[a](priority: float, value: a, q: PQueue[a]) -> PQueue[a]` — O(1) insert (smallest priority popped first).
- `peek[a](q: PQueue[a]) -> Option[(float, a)]` — minimum entry without removing.
- `pop[a](q: PQueue[a]) -> Option[((float, a), PQueue[a])]` — remove and return minimum entry plus remaining heap (amortized O(log n)).
- `fromList[a](items: [(float, a)]) -> PQueue[a]` — build queue from `(priority, value)` pairs.
- `toSortedList[a](q: PQueue[a]) -> [(float, a)]` — drain queue in non-decreasing priority order.
- `popK[a](k: int, q: PQueue[a]) -> ([(float, a)], PQueue[a])` — pop up to `k` smallest entries (`[]` when `k <= 0`).

## Notes

- Min-heap ordering on `float` priorities (tie order is unspecified across pairing-heap `mergePairs`). For max-heap order, negate the priority on push/pop.
- Contracts on polymorphic `PQueue[a]` functions are checked at runtime; Z3 skips polymorphic type variables (`PUB016`).

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode heap.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | Smallest-first push and pop | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Fredman, M. L., Sedgewick, R., Sleator, D. D. and Tarjan, R. E. (1986). The Pairing Heap: A New Form of Self-Adjusting Heap. Algorithmica 1(1), 111-129. <https://doi.org/10.1007/BF01840439> — Pairing heap.
- Okasaki, C. (1998). Purely Functional Data Structures. Cambridge University Press. <https://doi.org/10.1017/CBO9780511530104> — Functional pairing heap.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/pqueue) holds the same list for programs.
