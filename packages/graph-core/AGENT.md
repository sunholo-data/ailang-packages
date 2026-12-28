# sunholo/graph_core

## When to use this package
Pure directed and undirected weighted graph ADT (`[effects] max = []`, 0 external dependencies) backed by `std/map` persistent maps for deterministic sorted traversal (Axiom A1), plus Graphviz DOT and Mermaid flowchart exporters.

## Quick start
```ailang
import pkg/sunholo/graph_core/graph (
  empty, addNode, addEdge, hasEdge, neighbors, edges,
  subgraph, reverseGraph, toDot, toMermaid
)

let g = addEdge(addEdge(empty(true), "a", "b", 1.5), "b", "c", 2.0);
let dot = toDot(g);
let mermaid = toMermaid(g);
```

## Exported types & functions (`sunholo/graph_core/graph`)
- Types: `NodeId` (`string`), `Edge` (`{ from: NodeId, to: NodeId, weight: float }`), `Graph` (`{ directed: bool, adj: Map[NodeId, Map[NodeId, float]] }`).
- Construction: `empty`, `addNode`, `addEdge`, `addUndirectedEdge`, `removeNode`, `removeEdge`.
- Queries: `hasNode`, `hasEdge`, `edgeWeight`, `nodes`, `edges`, `neighbors`, `inNeighbors`, `outDegree`, `inDegree`, `degree`, `nodeCount`, `edgeCount`.
- Transforms: `subgraph`, `reverseGraph`.
- Exporters: `toDot`, `toMermaid`.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode graph.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits & Inspiration

Directed and undirected weighted graph representations are inspired by **Python NetworkX**, with exporters targeting **Graphviz DOT** and **Mermaid.js** syntax.

This is a clean-room **Apache-2.0** AILANG implementation (zero copied code).
