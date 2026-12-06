## What this proof uses
- Standing assumptions: a parity `j ∈ {0, 1}` and a real `δ > 0`; below, a real `T > 0` and complex coefficients `α` with every `|α(n)| ≤ 1`. {lean New.sum_integral_norm_thetaSeries_div_le}
- Theta series: for coefficients `c`, `θ_c(u) = u^(1/2) Σ_{n ≥ 1} c(n) w(n u)` with `w(z) = z^j e^(−π z²)`; `θ_v` is the series with coefficients `α(n) (−v/n°)`, with `n°` the odd part of `n` and `(−v/n°)` the Jacobi symbol. {lean New.thetaSeries} {lean New.gaussianTheta} {lean New.gaussianMonomial}
- Twisted coefficients (`norm_mul_jacobiSym_le_one`): for whole numbers `v` and `n`, `|α(n) (−v/n°)| ≤ 1` when every `|α(n)| ≤ 1`. {lean New.norm_mul_jacobiSym_le_one}
- Integrability (`integrableOn_norm_thetaSeries_div`): if every `|c(n)| ≤ 1` and `ε > 0`, then `|θ_c(u)| / u` is integrable over `u > ε`. {lean New.integrableOn_norm_thetaSeries_div}
- The mean value estimate (`sum_sq_thetaSeries_jacobiSym_le`): for `j` and `δ > 0` some `C` has, for all `T > 0`, all `u ≥ 1/T` and all `α` with every `|α(n)| ≤ 1`, `Σ_v |θ_v(u)|² ≤ C T² u^(−2δ)`, with `v` over the whole numbers in `(0, T²]`. {lean New.sum_sq_thetaSeries_jacobiSym_le}

## Proof
1. Take `C` from the mean value estimate for `j` and `δ`. {lean lines 583-583}
2. The constant claimed is `√C/δ`: fix `T > 0` and `α` with every `|α(n)| ≤ 1`. {lean lines 584-584}
3. For each whole number `v`, let `θ_v` be the series with coefficients `α(n) (−v/n°)`. {lean lines 585-585}
4. These coefficients have size at most `1` (twisted coefficients), so `|θ_v(u)| / u` is integrable over `u > 1/T`. {lean lines 586-587}
5. Fix `u > 1/T`. There are at most `T²` values of `v`, so Cauchy–Schwarz and the mean value estimate give `Σ_v |θ_v(u)| ≤ √(T² · C T² u^(−2δ)) = √C T² u^(−δ)`. {lean lines 588-598}
6. By step 4 the sum over `v` passes inside the integral, and by step 5 the integrand is at most `√C T² u^(−δ−1)`. Its integral over `u > 1/T` is `√C T² T^δ/δ = (√C/δ) T^(2+δ)`. {lean lines 599-610}

## About this proof
The mean value estimate bounds the squares `|θ_v(u)|²`, summed over the at most `T²` values of `v`, by `C T² u^(−2δ)`. Cauchy–Schwarz turns this into `√C T² u^(−δ)` for the sum of the absolute values, and the extra decay `u^(−δ)` is what makes the integral against `du/u` converge: the bound `u^(−δ−1)` integrates over `u > 1/T` to `T^δ/δ`. Its user, `sum_thetaTailIntegral_le`, applies it to `α` and to `n ↦ α(n) μ(n)`, with `μ` the Möbius function, to bound the sum over `v` of the measures of cancellation, each of which is one such integral for the coefficients `α(n) (−v/n°)` plus one for `α(n) μ(n) (−v/n°)`.

## Not opened
- The proofs of the mean value estimate, of integrability and of the bound on twisted coefficients.
- Cauchy–Schwarz for finite sums, `(Σ_{v ∈ V} a_v)² ≤ |V| Σ_{v ∈ V} a_v²`, the integrability of `u^(−δ−1)` over `u > ε` and its integral there, `ε^(−δ)/δ`; all are from Mathlib.
