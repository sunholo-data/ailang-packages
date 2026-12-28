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

## Credits & Inspiration

Priority queue operations are inspired by **Python `heapq`** and **`queue.PriorityQueue`**, implemented as a purely functional pairing min-heap following **Fredman, Sedgewick, Sleator & Tarjan (1986)**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
