# sunholo/graph_algo

## When to use this package
Pure graph algorithms over `sunholo/graph_core.Graph`, using `sunholo/deque` for traversals/Kahn's ordering and `sunholo/pqueue` for Dijkstra (`[effects] max = []`).

## Quick start
```ailang
import pkg/sunholo/graph_core/graph (empty, addEdge)
import pkg/sunholo/graph_algo/algo (bfs, dfs, dijkstra, shortestPath, topoSort, kruskalMst, pageRank)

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
- `connectedComponents(g: Graph) -> [[NodeId]]`
- `tarjanScc(g: Graph) -> [[NodeId]]`
- `kruskalMst(g: Graph) -> ([Edge], float)`
- `pageRank(g: Graph, damping: float, iterations: int) -> Map[NodeId, float]`

## Semantics & notes
- Deterministic tie-breaking via `std/map` sorted keys (`graph_core.nodes`, `neighbors`).
- `dijkstra` and `shortestPath` assume non-negative edge weights; use `bellmanFord` when negative weights or negative cycles may be present.
- `bellmanFord` detects negative cycles reachable from `start` and returns `Err(...)`.
- `topoSort` requires a directed graph (`Err` on undirected graphs or cycles).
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

## Credits & Inspiration

API inspired by Python `NetworkX` and R `igraph`, implementing textbook graph algorithms from Cormen, Leiserson, Rivest, and Stein (*CLRS*), including Dijkstra (1959), Kruskal MST (1956), Tarjan's strongly connected components (1972), Bellman-Ford, and Brin & Page's PageRank (1998).

This is a clean-room Apache-2.0 AILANG implementation (zero copied code).
