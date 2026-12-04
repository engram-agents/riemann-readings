## What this proof uses
- Standing assumptions: a parity `j ∈ {0, 1}`, a real `δ > 0` and a height `H`. The weight of parity `j` is `w(z) = z^j e^(−π z²)`; for coefficients `c(n)`, the theta series is `θ_c(u) = u^(1/2) ∑_{n ≥ 1} c(n) w(n u)`; `μ` is the Möbius function. {lean New.eventually_rpow_lt_thetaTailIntegral} {lean New.gaussianMonomial} {lean New.thetaSeries}
- The theta tail: for a character `χ` and `T > 0`, `J(χ, T) = ∫_{1/T}^∞ (|θ_χ(u)| + |θ_{μχ}(u)|) du / u`, where `μχ` has the coefficients `χ(n) μ(n)`. {lean New.thetaTailIntegral}
- The Mellin transform of the weight: `Γ_j(s) = ∫_0^∞ w(z) z^s dz / z`. {lean New.gaussianMellin}
- The three-lines bound: for each `j` there is a constant `C` such that, if `δ, T > 0`, `χ ≠ 1` is primitive of conductor `q ≤ T²` with `χ(−1) = (−1)^j` and `J(χ, T) ≤ T^(2δ)`, then every zero `s` of `L(s, χ)` with `1/2 + 9δ ≤ re s ≤ 1` has `|Γ_j(s)|² ≤ C T^(−2δ)`. {lean New.three_lines_bound_of_LFunction_eq_zero}
- No small values of `Γ_j`: on a compact set inside the half plane `re s > 0`, `|Γ_j|` has a positive lower bound. {lean New.exists_pos_le_norm_gaussianMellin}
- No zero at `re s ≥ 1`: for a Dirichlet character `χ ≠ 1`, `L(s, χ) ≠ 0` when `re s ≥ 1`. {lean DirichletCharacter.LFunction_ne_zero_of_one_le_re}

## Proof
1. The three-lines bound gives the constant `C` for the parity `j`. {lean lines 280-280}
2. The rectangle `1/2 ≤ re s ≤ 1`, `|im s| ≤ H` is compact, a product of closed intervals, and lies in `re s > 0`, so `|Γ_j| ≥ ε` on it for some `ε > 0`. {lean lines 281-285}
3. As `δ > 0`, `T^(−2δ)` tends to `0`, so every large enough `T` has `C T^(−2δ) < ε²` and `T > 0`. Fix such a `T`, and `q`, `χ`, `s` with the hypotheses of the statement. {lean lines 286-289}
4. Then `re s ≤ 1`, as `L(s, χ)` has no zero with `re s ≥ 1`. {lean lines 290-291}
5. Suppose, for a contradiction, that `J(χ, T) ≤ T^(2δ)`. Then `s` lies in the rectangle, as `re s ≥ 1/2 + 9δ > 1/2`, and `ε² ≤ |Γ_j(s)|² ≤ C T^(−2δ)` by step 2 and the three-lines bound, against step 3. {lean lines 292-296}

## About this proof
The three-lines bound does the analytic work: a zero of `L(s, χ)` with `1/2 + 9δ ≤ re s ≤ 1` forces `|Γ_j(s)|²` down to at most `C T^(−2δ)`, unless the theta tail `J(χ, T)` exceeds `T^(2δ)`. This proof only adds that `|Γ_j|` cannot be that small on a fixed rectangle, where it has no zero, so for large `T` the tail must be large. The height `H` fixes the rectangle, which is why `T` must be large in terms of `H` as well as `δ`. Its user is `exists_card_zero_quadTwist_le`, which applies it to each quadratic twist of a fixed primitive character by a prime `≡ 7 mod 8` that has a zero with `re s ≥ 1/2 + 9δ`, `|im s| ≤ H`, and so bounds the number of such primes by `O(T^(2−δ))`.

## Not opened
- The proof of the three-lines bound.
- The proofs of the lower bound for `Γ_j` and of the absence of zeros at `re s ≥ 1`.
