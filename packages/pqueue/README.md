# sunholo/pqueue

Serve the lowest numeric priority first using a pure pairing heap. No effects are required.

```sh
ailang install sunholo/pqueue@latest
```

Save this as `example_test.ail` in your package and run `ailang test example_test.ail`.

```ailang
module local/example/example_test

import std/option (Some)
import pkg/sunholo/pqueue/heap (fromList, peek)

test "inspect the next job" {
  let jobs = fromList([(5.0, "archive"), (1.0, "restore")]);
  peek(jobs) == Some((1.0, "restore"))
}
```

Use `heap.push` to add a job, `popK` to take a batch, and `merge` to combine queues. Jobs with equal priority may come out in any order.

See [AGENT.md](AGENT.md) for the full API.
