# Changelog

## 0.1.0

Initial release of `sunholo/prng`:
- Pure deterministic SplitMix64 PRNG (`sunholo/prng/rng`) with explicit `Rng` state, disjoint `split`, unbiased `nextRange`, exact 53-bit `nextFloat` in `[0.0, 1.0)`, `nextBool`, and `nextBernoulli`.
- Continuous and discrete samplers (`sunholo/prng/dist`): Box-Muller `nextNormal`/`nextNormalWith`, `nextExponential`, Marsaglia-Tsang `nextGamma`, `nextBeta`, Knuth/PTRS `nextPoisson`, and Bernoulli/waiting-time/BTRS `nextBinomial`.
- Collection samplers (`sunholo/prng/sample`): `chooseCategorical`, Fisher-Yates `shuffle`, O(n) `bootstrapSample`, `uniformFloats`, and `normalFloats`.
- Frozen SplitMix64, split, Box-Muller, and Exponential reference vectors plus statistical moment sanity tests and algebraic properties.
