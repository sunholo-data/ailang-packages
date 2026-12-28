# sunholo/deque — Agent Guide

Layer 1 pure amortized O(1) banker's double-ended queue (`[effects] max = []`, zero external package dependencies).

## Import Paths

```ailang
import pkg/sunholo/deque/deque (Deque, empty, isEmpty, size, pushFront, pushBack, peekFront, peekBack, popFront, popBack, fromList, toList, reverse, takeFront, takeBack)
```

## Module Signatures

### `sunholo/deque/deque`

- `type Deque[a] = { count: int, front: [a], back: [a] }` (invariant: `count == length(front) + length(back)`)
- `empty[a]() -> Deque[a]`
- `isEmpty[a](d: Deque[a]) -> bool`
- `size[a](d: Deque[a]) -> int` — O(1)
- `pushFront[a](x: a, d: Deque[a]) -> Deque[a]` — O(1)
- `pushBack[a](x: a, d: Deque[a]) -> Deque[a]` — O(1)
- `peekFront[a](d: Deque[a]) -> Option[a]` — amortized O(1)
- `peekBack[a](d: Deque[a]) -> Option[a]` — amortized O(1)
- `popFront[a](d: Deque[a]) -> Option[(a, Deque[a])]` — amortized O(1) (splits `back` in half when `front` is empty)
- `popBack[a](d: Deque[a]) -> Option[(a, Deque[a])]` — amortized O(1) (splits `front` in half when `back` is empty)
- `fromList[a](xs: [a]) -> Deque[a]` — O(1)
- `toList[a](d: Deque[a]) -> [a]` — O(n) front-to-back order
- `reverse[a](d: Deque[a]) -> Deque[a]` — O(1) (swaps `front` and `back`)
- `takeFront[a](n: int, d: Deque[a]) -> ([a], Deque[a])` — pops up to `n` elements from the front
- `takeBack[a](n: int, d: Deque[a]) -> ([a], Deque[a])` — pops up to `n` elements from the back (returned in pop order: back-most first)

## Validation

```sh
ailang check --package .
ailang check --strict-bytecode deque.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Double-ended queue operations are inspired by **Python `collections.deque`**, implemented as an amortized O(1) banker's deque following **Chris Okasaki's *Purely Functional Data Structures* (1998)**.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
