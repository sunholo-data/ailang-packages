# sunholo/distributions

Compute probabilities, quantiles and moments for continuous and discrete
distributions. All functions are pure and require no effects.

For a project beside the `packages` directory, add this entry under
`[dependencies]` in `ailang.toml` and run `ailang lock`.

```toml
"sunholo/distributions" = { path = "../packages/distributions" }
```

Find the probability that a standard normal draw is at most zero (0.5).

```ailang
module example

import pkg/sunholo/distributions/types (Normal)
import pkg/sunholo/distributions/continuous (cdf)

export pure func main() -> float = cdf(Normal(0.0, 1.0), 0.0)
```

Choose a distribution in `types`. Use `continuous` for densities and cumulative
probabilities, or `discrete` for probability masses and count quantiles. For
upper tails, use `sf` or `discreteSf` to avoid subtracting a number close to one
from one.

Save the example as `example.ail` and run `ailang run --entry main example.ail`.

See [AGENT.md](AGENT.md) for the full guide.
