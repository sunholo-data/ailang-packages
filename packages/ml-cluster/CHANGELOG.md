# Changelog

## 0.2.0

- New: `kmeansBest` runs `kmeans` from several starts and keeps the lowest inertia.
- The guide says that `kmeans` makes one start, which can end in a poor grouping.
- Existing functions give the same results as before.
- Ships the licence text, and lists its sources in `ailang.toml`.

## 0.1.2

- NaN or infinite coordinates, and a NaN `eps`, give `None` in every function. They gave ordinary-looking clusters before.

## 0.1.1

- `AGENT.md` and `CREDITS.toml` list the projects, publications, authors and licences this package builds on.
- The statement "clean-room, zero copied code" is replaced by what the records show.
- Where notes below say "oracle", the expected values come from: written by hand; no other program was run, except two silhouette values from Python the writing agent wrote.
- Corrected comments, documentation and test names that claimed comparisons nobody had run or that were inaccurate. No behaviour change.
- Uses `sunholo/prng` 0.1.1.

## 0.1.0

Initial release of `sunholo/ml_cluster`:
- Pure deterministic clustering (`sunholo/ml_cluster/cluster`) built on `sunholo/prng`: `KMeansResult`, `DbscanResult`, `sqDist`, `kmeans` (k-means++ initialization with explicit seed + Lloyd iteration), `predictKmeans`, `dbscan` (noise labeled `-1`), `silhouetteScore`, and `agglomerativeSingle` (single-linkage hierarchical clustering).
- Frozen Python 3 reference oracle tests, determinism/bounds property tests, `ailang disasm` audit, and pure `_smoke.ail`.
