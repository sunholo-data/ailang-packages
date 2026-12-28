# Changelog

## 0.1.0

Initial release of `sunholo/graph_algo`:
- Pure graph algorithms built on `sunholo/graph_core`, `sunholo/pqueue`, and `sunholo/deque`.
- Traversals: `bfs`, `dfs`.
- Shortest paths: `dijkstra`, `shortestPath`, `bellmanFord` (detects negative cycles reachable from `start`).
- Ordering & cycles: `topoSort` (Kahn's algorithm), `hasCycle`.
- Structure: `connectedComponents`, `tarjanScc`, `kruskalMst`.
- Centrality: `pageRank` (with dangling-node mass redistribution).
- Native frozen Python oracle tests, property tests, and pure `_smoke.ail`.
