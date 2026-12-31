# sunholo/graph_algo

Find shortest paths, order dependencies and identify connected components
in graphs built with `sunholo/graph_core`.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/graph_algo" = { path = "../ailang-packages/packages/graph-algo" }
"sunholo/graph_core" = { path = "../ailang-packages/packages/graph-core" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import std/option (Some)
import pkg/sunholo/graph_core/graph (empty, addEdge)
import pkg/sunholo/graph_algo/algo (shortestPath)

test "a transfer costs less than the direct route" {
  let direct = addEdge(empty(true), "A", "C", 5.0);
  let routes = addEdge(addEdge(direct, "A", "B", 1.0), "B", "C", 2.0);
  match shortestPath(routes, "A", "C") {
    Some((cost, path)) => cost == 3.0 && path == ["A", "B", "C"],
    _ => false
  }
}
```

In `algo`, `shortestPath` and `dijkstra` assume nonnegative weights. Use
`bellmanFord` if an edge can have negative weight. The module also provides
`bfs`, `dfs`, `topoSort`, `connectedComponents`, `tarjanScc` and `pageRank`.

See [AGENT.md](AGENT.md) for the full guide.
