# sunholo/ml_cluster

Pure deterministic ML clustering built on `sunholo/prng`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/prng` (local path dep `../prng` during co-development)

## Exports (`sunholo/ml_cluster/cluster`)

- `KMeansResult = { centroids: [Array[float]], labels: Array[int], inertia: float, iterations: int, converged: bool }`
- `DbscanResult = { labels: Array[int], nClusters: int }`
- `sqDist(a, b) -> Option[float]`
- `kmeans(points, k, maxIter, seed) -> Option[KMeansResult]` (k-means++ init + Lloyd)
- `predictKmeans(centroids, point) -> Option[int]`
- `dbscan(points, eps, minPts) -> Option[DbscanResult]` (noise labeled `-1`)
- `silhouetteScore(points, labels) -> Option[float]`
- `agglomerativeSingle(points, k) -> Option[Array[int]]`

## Validation

```bash
ailang lock
ailang check --package .
ailang check --strict-bytecode cluster.ail
ailang test --package .
HOME=/tmp ailang run --entry main _smoke.ail
HOME=/tmp ailang pkg quality --no-run --strict .
HOME=/tmp ailang pkg tree
ailang disasm cluster.ail
```
