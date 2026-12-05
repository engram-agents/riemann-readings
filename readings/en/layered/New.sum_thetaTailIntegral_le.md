## What this proof uses
- Standing assumptions: a parity `j ∈ {0, 1}` and a real `δ > 0`; below, a real `T > 0` and complex coefficients `α` with every `|α(n)| ≤ 1`. {lean New.sum_thetaTailIntegral_le}
- Theta series: for coefficients `c`, `θ_c(u) = u^(1/2) Σ_{n ≥ 1} c(n) w(n u)` with `w(z) = z^j e^(−π z²)`; the measure of cancellation `J_j(c, T)` is the integral over `u > 1/T` of `(|θ_c(u)| + |θ_{μc}(u)|) / u`, `θ_{μc}` the series with coefficients `c(n) μ(n)` and `μ` the Möbius function. {lean New.thetaSeries} {lean New.gaussianTheta} {lean New.thetaTailIntegral}
- Twisted coefficients (`norm_mul_jacobiSym_le_one`): for whole numbers `v` and `n`, with `n°` the odd part of `n` and `(−v/n°)` the Jacobi symbol, `|α(n) (−v/n°)| ≤ 1` when every `|α(n)| ≤ 1`. {lean New.norm_mul_jacobiSym_le_one}
- Möbius (`norm_mul_moebius_le_one`): if every `|c(n)| ≤ 1`, then every `|c(n) μ(n)| ≤ 1`. {lean New.norm_mul_moebius_le_one}
- Splitting (`thetaTailIntegral_eq_add`): for every `|c(n)| ≤ 1` and `T > 0`, `J_j(c, T)` is the integral over `u > 1/T` of `|θ_c(u)| / u` plus the integral over `u > 1/T` of `|θ_{μc}(u)| / u`. {lean New.thetaTailIntegral_eq_add}
- The one-series bound (`sum_integral_norm_thetaSeries_div_le`): for `j` and `δ > 0` some `C` has, for all `T > 0` and all `α` with every `|α(n)| ≤ 1`, `Σ_v ∫_{u > 1/T} |θ_v(u)| du / u ≤ C T^(2+δ)`, `θ_v` the series with coefficients `α(n) (−v/n°)` and `v` over the whole numbers in `(0, T²]`. {lean New.sum_integral_norm_thetaSeries_div_le}

## Proof
1. Take `C` from the one-series bound for `j` and `δ`. {lean lines 619-619}
2. The constant claimed is `2C`: fix `T > 0` and `α` with every `|α(n)| ≤ 1`. {lean lines 620-620}
3. Each `α(n) (−v/n°)` has size at most `1`, so splitting writes each term as two integrals. The second series has coefficients `α(n) (−v/n°) μ(n) = (α(n) μ(n)) (−v/n°)`, so the sum over `v` is a one-series sum for `α` plus one for `n ↦ α(n) μ(n)`. {lean lines 621-623}
4. The one-series bound applies to `α` and, by the Möbius bound, to `n ↦ α(n) μ(n)`: each sum is at most `C T^(2+δ)`, so the whole sum is at most `2C T^(2+δ)`. {lean lines 624-624}

## About this proof
This is a mean bound: summed over the whole numbers `0 < v ≤ T²`, the measures of cancellation of the twisted coefficients `α(n) (−v/n°)` are at most `C T^(2+δ)`, so their average over `v` is at most about `T^δ`. The analysis is in the one-series bound, which handles one theta series per `v` (its proof uses Cauchy–Schwarz and a mean value estimate). The measure of cancellation has two series, the second weighted by the Möbius function; twisting by `(−v/n°)` and multiplying by `μ(n)` commute, so the second is again of the one-series form, with `α` replaced by `n ↦ α(n) μ(n)`, which still has size at most `1`. The constant only doubles. Its user takes for `α` a primitive Dirichlet character. Among the `v` it picks out the primes `≡ 7` mod `8`, prime to the character's modulus and in range, whose twist has a zero at least a fixed distance to the right of the critical line and of bounded height; for all large `T`, each such term is above `T^(2δ)`, so this sum bounds how many such primes there are.

## Not opened
- The proofs of the one-series bound, splitting and the two size bounds.
- The definitions of the Jacobi symbol, the Möbius function and the odd part, beyond the words above.
