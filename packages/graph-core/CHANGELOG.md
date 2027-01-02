# Changelog

## 0.1.2

- New exporters `toDotWith(g, opts)` and `toMermaidWith(g, opts)`: pass
  `{weights: false}` to omit the edge weight labels (e.g. when weights carry
  no meaning); `{weights: true}` reproduces the current output exactly.
- `toDot` and `toMermaid` are unchanged in behaviour — they now delegate to
  the `With` variants with `{weights: true}`.
- Native tests pin the exact DOT/Mermaid output of both option values, for
  directed and undirected graphs, and assert `toDot`/`toMermaid` still equal
  the weights-on output.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- No behaviour change.

## 0.1.0

Initial release of `sunholo/graph_core`:
- Pure directed and undirected weighted `Graph` ADT (`NodeId`, `Edge`, `Graph`).
- Node/edge operations (`empty`, `addNode`, `addEdge`, `addUndirectedEdge`, `removeNode`, `removeEdge`).
- Deterministic query operations (`hasNode`, `hasEdge`, `edgeWeight`, `nodes`, `edges`, `neighbors`, `inNeighbors`, `outDegree`, `inDegree`, `degree`, `nodeCount`, `edgeCount`).
- Transforms (`subgraph`, `reverseGraph`) and exporters (`toDot`, `toMermaid`).
- Native tests, property tests, and pure `_smoke.ail`.
