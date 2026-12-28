# Changelog

## 0.1.0

Initial release of `sunholo/ml_cluster`:
- Pure deterministic clustering (`sunholo/ml_cluster/cluster`) built on `sunholo/prng`: `KMeansResult`, `DbscanResult`, `sqDist`, `kmeans` (k-means++ initialization with explicit seed + Lloyd iteration), `predictKmeans`, `dbscan` (noise labeled `-1`), `silhouetteScore`, and `agglomerativeSingle` (single-linkage hierarchical clustering).
- Frozen Python 3 reference oracle tests, determinism/bounds property tests, `ailang disasm` audit, and pure `_smoke.ail`.
