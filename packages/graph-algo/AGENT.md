# sunholo/graph_algo

## When to use this package
Pure graph algorithms over `sunholo/graph_core.Graph`, using `sunholo/deque` for traversals/Kahn's ordering and `sunholo/pqueue` for Dijkstra (`[effects] max = []`).

## Quick start
```ailang
import pkg/sunholo/graph_core/graph (empty, addEdge)
import pkg/sunholo/graph_algo/algo (bfs, dfs, dijkstra, shortestPath, topoSort, findCycle, kruskalMst, pageRank)

let g = addEdge(addEdge(empty(true), "a", "b", 1.0), "b", "c", 2.5);
let sp = shortestPath(g, "a", "c");
```

## Exported functions (`sunholo/graph_algo/algo`)
- `bfs(g: Graph, start: NodeId) -> [NodeId]`
- `dfs(g: Graph, start: NodeId) -> [NodeId]`
- `dijkstra(g: Graph, start: NodeId) -> (Map[NodeId, float], Map[NodeId, NodeId])`
- `shortestPath(g: Graph, start: NodeId, goal: NodeId) -> Option[(float, [NodeId])]`
- `bellmanFord(g: Graph, start: NodeId) -> Result[(Map[NodeId, float], Map[NodeId, NodeId]), string]`
- `topoSort(g: Graph) -> Result[[NodeId], string]`
- `hasCycle(g: Graph) -> bool`
- `findCycle(g: Graph) -> Option[[NodeId]]`
- `connectedComponents(g: Graph) -> [[NodeId]]`
- `tarjanScc(g: Graph) -> [[NodeId]]`
- `kruskalMst(g: Graph) -> ([Edge], float)`
- `pageRank(g: Graph, damping: float, iterations: int) -> Map[NodeId, float]`

## Semantics & notes
- Deterministic tie-breaking via `std/map` sorted keys (`graph_core.nodes`, `neighbors`).
- `dijkstra` and `shortestPath` assume non-negative edge weights; use `bellmanFord` when negative weights or negative cycles may be present.
- `bellmanFord` detects negative cycles reachable from `start` and returns `Err(...)`.
- `topoSort` requires a directed graph (`Err` on undirected graphs or cycles). On a cycle it names one cycle in edge order in the error message, e.g. `graph contains a cycle: a -> b -> d -> a`.
- `findCycle` returns one cycle of the graph in traversal order, closed by repeating its first node (`Some(["a", "b", "d", "a"])`; a self-loop yields `Some(["x", "x"])`), or `None` when the graph is empty or acyclic. It works on directed and undirected graphs; which cycle is returned (and its start node) is deterministic — sorted node and neighbor order.
- `connectedComponents` returns weakly connected components for directed graphs and connected components for undirected graphs, each sorted ascending and ordered by first node.
- `tarjanScc` returns each strongly connected component sorted ascending, and the outer list sorted by each component's first node.
- `kruskalMst` sorts edges by `(weight, from, to)`, skips self-loops, and returns a minimum spanning forest for disconnected graphs.
- `pageRank` redistributes dangling-node (out-degree 0) rank mass uniformly so total rank sums to `1.0`.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode algo.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [NetworkX](https://github.com/networkx/networkx) 3.7 | interface modelled on | Function names and the uniform dangling-node treatment in PageRank | NetworkX Developers (Aric Hagberg, Dan Schult, Pieter Swart) | [BSD-3-Clause](https://github.com/networkx/networkx/blob/networkx-3.7/LICENSE.txt) |

Publications and standards:

- Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. Numerische Mathematik, 1, 269-271. <https://doi.org/10.1007/BF01386390> — Shortest paths.
- Tarjan, R. (1972). Depth-first search and linear graph algorithms. SIAM Journal on Computing, 1(2), 146-160. <https://doi.org/10.1137/0201010> — Strongly connected components.
- Kruskal, J. B. (1956). On the shortest spanning subtree of a graph and the traveling salesman problem. Proceedings of the American Mathematical Society, 7(1), 48-50. <https://doi.org/10.1090/S0002-9939-1956-0078686-7> — Minimum spanning tree.
- Kahn, A. B. (1962). Topological sorting of large networks. Communications of the ACM, 5(11), 558-562. <https://doi.org/10.1145/368996.369025> — Topological sort.
- Page, L., Brin, S., Motwani, R. and Winograd, T. (1999). The PageRank citation ranking: bringing order to the web. Stanford InfoLab Technical Report. — PageRank.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C. (2009). Introduction to Algorithms, 3rd edition. MIT Press. — Textbook algorithms and two example graphs.

Expected values in the tests: formulas the writing agent coded itself in plain Python, not the credited programs. Two example graphs are credited to the textbook *Introduction to Algorithms*.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/graph-algo) holds the same list for programs.
