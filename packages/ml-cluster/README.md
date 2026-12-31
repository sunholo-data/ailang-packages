# sunholo/ml_cluster

Group points with k-means, DBSCAN or single-linkage clustering. All functions
are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/ml_cluster" = { path = "../packages/ml-cluster" }
```

Assign a point to the nearer of two centroids. The second centroid has index 1,
so the result is `Some(1)`.

```ailang
module example

import pkg/sunholo/ml_cluster/cluster (predictKmeans)
import std/array (fromList)
import std/option (Option)

export pure func main() -> Option[int] {
  let centers = [fromList([0.0, 0.0]), fromList([5.0, 5.0])]
  predictKmeans(centers, fromList([4.0, 5.0]))
}
```

In `cluster`, use `kmeansBest` to keep the lowest-inertia fit across several
seeded starts. `dbscan` labels noise with -1. `silhouetteScore` measures how
well points fit their assigned groups.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
