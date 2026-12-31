# sunholo/graph_core

Build directed or undirected graphs with string node IDs and weighted edges,
then export them as Graphviz DOT or Mermaid diagrams.
The package is pure (`[effects] max = []`).

With this repository checked out as `ailang-packages` beside your project,
add the following to your `ailang.toml`.

```toml
[dependencies]
"sunholo/graph_core" = { path = "../ailang-packages/packages/graph-core" }
```

Save this as `example_test.ail` in your project root, replacing `demo/app` with
your package name. Run `ailang lock && ailang test example_test.ail`.

```ailang
module demo/app/example_test

import pkg/sunholo/graph_core/graph (empty, addEdge, hasEdge, reverseGraph)

test "reverse a directed connection" {
  let route = addEdge(empty(true), "port", "station", 2.5);
  let back = reverseGraph(route);
  hasEdge(back, "station", "port") && !hasEdge(back, "port", "station")
}
```

In `graph`, pass `true` to `empty` for directed edges or `false` for undirected
edges. Use `neighbors` to inspect connections, `subgraph` to select nodes,
and `toDot` or `toMermaid` to generate diagram text.

See [AGENT.md](AGENT.md) for the full guide.
