## What this proof uses
- Standing assumptions: a parity `j ∈ {0, 1}` and a real `δ > 0`; below, a real `T > 0`, a real `u ≥ 1/T` and complex coefficients `α` with every `|α(n)| ≤ 1`. {lean New.sum_sq_thetaSeries_jacobiSym_le}
- Theta series: for coefficients `c`, `θ_c(u) = u^(1/2) Σ_{n ≥ 1} c(n) w(n u)` with `w(z) = z^j e^(−π z²)`; `θ_v` is the series with coefficients `α(n) (−v/n°)`, with `n°` the odd part of `n` and `(−v/n°)` the Jacobi symbol. {lean New.thetaSeries} {lean New.gaussianTheta} {lean New.gaussianMonomial}
- Twisted coefficients (`norm_mul_jacobiSym_le_one`): for whole numbers `v` and `n`, `|α(n) (−v/n°)| ≤ 1` when every `|α(n)| ≤ 1`. {lean New.norm_mul_jacobiSym_le_one}
- The theta series bound (`summable_and_norm_gaussianTheta_le`): if every `|c(n)| ≤ 1` and `s > 0`, then `Σ_{n ≥ 1} c(n) w(n s)` converges, and its absolute value is at most `3 e^(−s)/s`. {lean New.summable_and_norm_gaussianTheta_le}
- The pair bound (`exists_summable_mul_norm_sum_jacobiSym_le`): for `j` and `δ > 0` there is a summable `K` on pairs `(n, n′)` of whole numbers `≥ 1` such that, for all `T > 0`, `u ≥ 1/T` and `n`, `n′`, `u |w(n u)| |w(n′ u)| |Σ_v (−v/(n n′)°)| ≤ K(n, n′) T² u^(−2δ)`, with `v` over the whole numbers in `(0, T²]`. {lean New.exists_summable_mul_norm_sum_jacobiSym_le}

## Proof
1. Take a summable `K` from the pair bound for `j` and `δ`. {lean lines 540-541}
2. The constant claimed is the sum of `K` over all pairs: fix `T > 0`, `u ≥ 1/T` and `α` with every `|α(n)| ≤ 1`. {lean lines 542-542}
3. Then `u > 0`. For `n ≥ 1` let `a_v(n) = u^(1/2) α(n) (−v/n°) w(n u)`; as the coefficients `α(n) (−v/n°)` have size at most `1`, the theta series bound makes `Σ_n a_v(n)` converge, to `θ_v(u)`. {lean lines 543-547}
4. Multiplying two absolutely convergent series, `Σ_v θ_v(u) θ_v(u)‾` is the sum over pairs `(n, n′)` of `Σ_v a_v(n) a_v(n′)‾`. {lean lines 548-551}
5. As `(n n′)° = n° n′°`, the Jacobi symbol is multiplicative in its lower entry and real, and `w` is real, `a_v(n) a_v(n′)‾ = α(n) α(n′)‾ u w(n u) w(n′ u) (−v/(n n′)°)`. {lean lines 552-559}
6. So `Σ_v |θ_v(u)|²` is at most the sum over pairs of `|α(n)| |α(n′)| u |w(n u)| |w(n′ u)| |Σ_v (−v/(n n′)°)|`. By the pair bound and `|α| ≤ 1`, that is at most `(Σ K) T² u^(−2δ)`. {lean lines 560-571}

## About this proof
Expanding `|θ_v(u)|²` gives a double sum over pairs `(n, n′)`, and summing over `v` first gathers all the dependence on `v` into one sum of Jacobi symbols, `Σ_v (−v/(n n′)°)`. The pair bound bounds each pair's term by `K(n, n′) T² u^(−2δ)` with `K` summable, so the sum of the `|θ_v(u)|²` over `v ≤ T²` is at most a constant times `T² u^(−2δ)`. The Lean calls this a form of an estimate of Elliott, which takes the place of Heath-Brown's quadratic large sieve here. Its user, `sum_integral_norm_thetaSeries_div_le`, turns it by Cauchy–Schwarz into a bound for `Σ_v |θ_v(u)|` and integrates over `u > 1/T`.

## Not opened
- The proofs of the pair bound, the theta series bound and the bound on twisted coefficients.
- From Mathlib: `(n n′)° = n° n′°`; the multiplicativity of the Jacobi symbol in its lower entry; the product of two absolutely convergent series as a sum over pairs; and bounding a sum by a summable majorant.
