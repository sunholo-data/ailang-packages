# sunholo/ml_cluster

Pure deterministic ML clustering built on `sunholo/prng`. Zero effects (`[effects] max = []`).

## Dependencies

- `sunholo/prng` (local path dep `../prng` during co-development)

## Exports (`sunholo/ml_cluster/cluster`)

- `KMeansResult = { centroids: [Array[float]], labels: Array[int], inertia: float, iterations: int, converged: bool }`
- `DbscanResult = { labels: Array[int], nClusters: int }`
- `sqDist(a, b) -> Option[float]`
- `kmeans(points, k, maxIter, seed) -> Option[KMeansResult]` (k-means++ init + Lloyd, one start)
- `kmeansBest(points, k, maxIter, nStarts, seed) -> Option[KMeansResult]` (lowest inertia of `nStarts` starts)
- `predictKmeans(centroids, point) -> Option[int]`
- `dbscan(points, eps, minPts) -> Option[DbscanResult]` (noise labeled `-1`)
- `silhouetteScore(points, labels) -> Option[float]`
- `agglomerativeSingle(points, k) -> Option[Array[int]]`

One start of k-means can end in a poor grouping. Use `kmeansBest`, with 10 or 20 starts, unless you choose the starts yourself. More starts help but do not guarantee the best grouping. scikit-learn's `KMeans` also makes one start by default with k-means++ (`n_init="auto"`).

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

## Credits

This package builds on the work of others, and we are grateful to them. It is not affiliated with or endorsed by any project or person named here.

| Project | Relationship | What | Authors | Licence |
|---|---|---|---|---|
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) 1.10.0 | interface modelled on | inertia, labels, noise label -1, silhouette score | The scikit-learn developers | [BSD-3-Clause](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/COPYING) |

Publications and standards:

- Arthur, D. and Vassilvitskii, S. (2007). k-means++: the advantages of careful seeding. Proceedings of the 18th Annual ACM-SIAM Symposium on Discrete Algorithms (SODA), 1027-1035. — Seeding.
- Lloyd, S. P. (1982). Least squares quantization in PCM. IEEE Transactions on Information Theory, 28(2), 129-137. <https://doi.org/10.1109/TIT.1982.1056489> — Lloyd iteration.
- Ester, M., Kriegel, H.-P., Sander, J. and Xu, X. (1996). A density-based algorithm for discovering clusters in large spatial databases with noise. Proceedings of KDD-96, 226-231. — DBSCAN.
- Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics, 20, 53-65. <https://doi.org/10.1016/0377-0427(87)90125-7> — Silhouette.

Expected values in the tests: written by hand; no other program was run, except two silhouette values from Python the writing agent wrote.

AI agents wrote this code. The saved logs show no source code of the credited projects being opened, but AI models are trained on public code, so we cannot say more than that. Corrections are welcome in the [issue tracker](https://github.com/sunholo-data/ailang-packages/issues).

`CREDITS.toml` in the [package directory](https://github.com/sunholo-data/ailang-packages/tree/main/packages/ml-cluster) holds the same list for programs.
