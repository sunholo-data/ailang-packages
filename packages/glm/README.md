# sunholo/glm

Fit linear, logistic and Poisson regression models and make predictions. All
functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/glm" = { path = "../packages/glm" }
```

Convert log odds of zero to a probability of 0.5 with the logistic link’s
inverse.

```ailang
module example

import pkg/sunholo/glm/types (sigmoid)

export pure func main() -> float = sigmoid(0.0)
```

Use `fit` for ordinary and weighted least squares, ridge, lasso, logistic and
Poisson fits. The `types` module defines model summaries and errors and provides
`predictLinear`, `predictProb` and `predictCount` for a matrix of new
observations.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
