# Changelog

## 0.1.0

Initial release of `sunholo/graph_core`:
- Pure directed and undirected weighted `Graph` ADT (`NodeId`, `Edge`, `Graph`).
- Node/edge operations (`empty`, `addNode`, `addEdge`, `addUndirectedEdge`, `removeNode`, `removeEdge`).
- Deterministic query operations (`hasNode`, `hasEdge`, `edgeWeight`, `nodes`, `edges`, `neighbors`, `inNeighbors`, `outDegree`, `inDegree`, `degree`, `nodeCount`, `edgeCount`).
- Transforms (`subgraph`, `reverseGraph`) and exporters (`toDot`, `toMermaid`).
- Native tests, property tests, and pure `_smoke.ail`.
