# Changelog

## 0.1.2

- Require AILANG 1.6.4 to match the minimum required by deque and pqueue.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: formulas the writing agent coded itself in plain Python, not the credited programs. Two example graphs are credited to the textbook *Introduction to Algorithms*.
- Uses `sunholo/graph_core` 0.1.1, `sunholo/pqueue` 0.1.1, `sunholo/deque` 0.1.1.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/graph_algo`:
- Pure graph algorithms built on `sunholo/graph_core`, `sunholo/pqueue`, and `sunholo/deque`.
- Traversals: `bfs`, `dfs`.
- Shortest paths: `dijkstra`, `shortestPath`, `bellmanFord` (detects negative cycles reachable from `start`).
- Ordering & cycles: `topoSort` (Kahn's algorithm), `hasCycle`.
- Structure: `connectedComponents`, `tarjanScc`, `kruskalMst`.
- Centrality: `pageRank` (with dangling-node mass redistribution).
- Native frozen Python oracle tests, property tests, and pure `_smoke.ail`.
