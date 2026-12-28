# sunholo/deque — Agent Guide

Layer 1 pure two-list double-ended queue, amortized O(1) when old versions are not reused (`[effects] max = []`, zero external package dependencies).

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
- `fromList[a](xs: [a]) -> Deque[a]` — O(n), to count the elements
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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Python (CPython)](https://github.com/python/cpython) 3.14.5 | interface modelled on | Push and pop at both ends | Python Software Foundation and contributors | [PSF-2.0](https://github.com/python/cpython/blob/v3.14.5/LICENSE) |

Publications and standards:

- Hoogerwoord, R. R. (1992). A Symmetric Set of Efficient List Operations. Journal of Functional Programming 2(4), 505-513. — Symmetric two-list representation.
- Okasaki, C. (1996). Purely Functional Data Structures. PhD thesis, Carnegie Mellon University. <https://www.cs.cmu.edu/~rwh/students/okasaki.pdf> — banker's deque and discussion of batched deques.
- Okasaki, C. (1998). Purely Functional Data Structures. Cambridge University Press. <https://doi.org/10.1017/CBO9780511530104> — Data structure described there.

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/deque) holds the same list for programs.
