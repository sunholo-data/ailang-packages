# sunholo/graph_core

## When to use this package
Pure directed and undirected weighted graph ADT (`[effects] max = []`, 0 external dependencies) backed by `std/map` persistent maps for deterministic sorted traversal (Axiom A1), plus Graphviz DOT and Mermaid flowchart exporters.

## Quick start
```ailang
import pkg/sunholo/graph_core/graph (
  empty, addNode, addEdge, hasEdge, neighbors, edges,
  subgraph, reverseGraph, toDot, toMermaid, toDotWith, toMermaidWith
)

let g = addEdge(addEdge(empty(true), "a", "b", 1.5), "b", "c", 2.0);
let dot = toDot(g);
let mermaid = toMermaid(g);
-- omit edge weight labels when weights carry no meaning:
let bareDot = toDotWith(g, {weights: false});
let bareMermaid = toMermaidWith(g, {weights: false});
```

## Exported types & functions (`sunholo/graph_core/graph`)
- Types: `NodeId` (`string`), `Edge` (`{ from: NodeId, to: NodeId, weight: float }`), `Graph` (`{ directed: bool, adj: Map[NodeId, Map[NodeId, float]] }`).
- Construction: `empty`, `addNode`, `addEdge`, `addUndirectedEdge`, `removeNode`, `removeEdge`.
- Queries: `hasNode`, `hasEdge`, `edgeWeight`, `nodes`, `edges`, `neighbors`, `inNeighbors`, `outDegree`, `inDegree`, `degree`, `nodeCount`, `edgeCount`.
- Transforms: `subgraph`, `reverseGraph`.
- Exporters: `toDot`, `toMermaid` (every edge labelled with its weight), plus `toDotWith(g, opts)` and `toMermaidWith(g, opts)` where `opts` is `{weights: bool}` — pass `{weights: false}` to leave the labels out.

## Validation
```bash
ailang check --package .
ailang check --strict-bytecode graph.ail
ailang test --package .
HOME=/tmp ailang pkg quality --strict .
```

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [Graphviz DOT language](https://graphviz.org/doc/info/lang.html) | specification | Output syntax of toDot | The Graphviz authors | [EPL-2.0](https://graphviz.org/license/) |
| [Mermaid flowchart syntax](https://mermaid.js.org/syntax/flowchart.html) | specification | Output syntax of toMermaid | Knut Sveidqvist and contributors | [MIT](https://github.com/mermaid-js/mermaid/blob/develop/LICENSE) |
| [NetworkX](https://github.com/networkx/networkx) 3.7 | interface modelled on | Operation names and directed/undirected behaviour | NetworkX Developers (Aric Hagberg, Dan Schult, Pieter Swart) | [BSD-3-Clause](https://github.com/networkx/networkx/blob/networkx-3.7/LICENSE.txt) |

Expected values in the tests: written by hand; no other program was run.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/graph-core) holds the same list for programs.
