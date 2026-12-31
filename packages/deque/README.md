# sunholo/deque

Build a queue that accepts new items at either end. All operations are pure and require no effects.

```sh
ailang install sunholo/deque@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import pkg/sunholo/deque/deque (fromList, pushFront, toList)

test "put an urgent job first" {
  let jobs = fromList(["build", "deploy"]);
  toList(pushFront("repair", jobs)) == ["repair", "build", "deploy"]
}
```

In `deque`, `peekFront` and `peekBack` inspect an item. `popFront` and `popBack` return the item and the remaining queue together, or `None` for an empty queue.

See [AGENT.md](AGENT.md) for the full API.
