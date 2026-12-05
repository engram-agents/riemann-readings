## What this proof uses
- Standing assumptions: a parity `j ∈ {0, 1}`. The weight of parity `j` is `w(y) = y^j e^(−π y²)`, `y > 0`; for coefficients `c(ℓ)`, the theta series is `θ_c(u) = u^(1/2) ∑_{ℓ ≥ 1} c(ℓ) w(ℓ u)`; `μ` is the Möbius function. {lean New.three_lines_bound_of_LFunction_eq_zero} {lean New.gaussianMonomial} {lean New.thetaSeries}
- The theta tail: for a character `χ` and `T > 0`, `J(χ, T) = ∫_{1/T}^∞ (|θ_χ(u)| + |θ_{μχ}(u)|) du / u`, where `μχ` has the coefficients `χ(ℓ) μ(ℓ)`. {lean New.thetaTailIntegral}
- The Mellin transform of the weight: `Γ_j(s) = ∫_0^∞ w(y) y^s dy / y`; it is holomorphic on `re s > 0` and bounded on `1/2 ≤ re s ≤ 2`. {lean New.gaussianMellin} {lean New.gaussianMellin_differentiableOn_and_bdd}
- The mollifier: `𝓜(s) = ∫_{1/T}^∞ θ_{μχ}(u) u^(s − 1/2) du / u`, the truncation at `1/T` of an integral for `Γ_j / L`. For `|χ(ℓ)| ≤ 1` and `T > 0` it is holomorphic on `re s > 0` and bounded on `1/2 ≤ re s ≤ 2`. {lean New.mollifier} {lean New.mollifier_differentiableOn_and_bounded}
- The left line: on `re z = 1/2`, `|𝓜| ≤ J(χ, T)` for `|χ(ℓ)| ≤ 1` and `T > 0`, and `|Γ_j L(·, χ)| ≤ 2 J(χ, T)` if moreover `χ ≠ 1` is primitive of parity `j` and conductor `q ≤ T²`. {lean New.norm_gaussianMellin_mul_LFunction_le} {lean New.norm_mollifier_le}
- The right line: for a Dirichlet character `χ` and `T > 0`, on `re z = 2` we have `|Γ_j(z) L(z, χ) 𝓜(z) − Γ_j(z)²| ≤ 9 / T`. {lean New.norm_mul_mollifier_sub_le}
- The theta sum: for `χ ≠ 1` of parity `j` modulo `q`, `|∑_{ℓ ≥ 1} χ(ℓ) w(ℓ u)| ≤ 3 q e^(1 − u)` for `u > 0`, and its Mellin transform at `re s > 0` is `Γ_j(s) L(s, χ)`. {lean New.gaussianTheta} {lean New.norm_gaussianTheta_char_le} {lean New.mellin_gaussianTheta_char}
- Bounded transforms: if `‖φ(u)‖ ≤ D e^(−u)` for `u > 0` and `φ` is measurable, its Mellin transform is holomorphic on `re s > 0` and bounded on `1/2 ≤ re s ≤ 2`. {lean New.mellin_differentiableOn_and_bounded}
- From Mathlib: for `χ ≠ 1`, `L(s, χ)` is entire. The three-lines theorem: if `F` is holomorphic on the open strip `σ₁ < re z < σ₂`, continuous and bounded on its closure, with `|F| ≤ U` on `re z = σ₁` and `|F| ≤ Q` on `re z = σ₂`, then `|F(z)| ≤ U^(1−ω) Q^ω` for `z` in the closed strip, with the interpolation exponent `ω = (re z − σ₁)/(σ₂ − σ₁)`.
- The conclusion: for each `j` there is a constant `C` such that, if `δ, T > 0`, `χ ≠ 1` is primitive of conductor `q ≤ T²` with `χ(−1) = (−1)^j` and `J(χ, T) ≤ T^(2δ)`, then every zero `s` of `L(s, χ)` with `1/2 + 9δ ≤ re s ≤ 1` has `|Γ_j(s)|² ≤ C T^(−2δ)`. {lean New.three_lines_bound_of_LFunction_eq_zero}

## Proof
1. Let `G` bound `|Γ_j|` on `1/2 ≤ re z ≤ 2`, and `C = 9 + G²`. {lean lines 212-217}
2. Fix `δ`, `T`, `q`, `χ`, `s` with the hypotheses. Then `T ≥ 1`, as `1 ≤ q ≤ T²`, and let `Ψ = Γ_j L(·, χ) 𝓜 − Γ_j²`. {lean lines 218-222}
3. On `re z = 1/2`, `|Γ_j L| ≤ 2 J(χ, T) ≤ 2 T^(2δ)` and `|𝓜| ≤ J(χ, T) ≤ T^(2δ)`, so `|Ψ| ≤ 2 T^(4δ) + G² ≤ C T^(4δ)`, as `T^(4δ) ≥ 1`. {lean lines 223-232}
4. On `re z = 2`, `|Ψ| ≤ 9 / T ≤ C T^(−1)`. {lean lines 233-235}
5. `Ψ` is holomorphic on `re z > 0`, as `Γ_j` and `𝓜` are and `L(·, χ)` is entire. On `1/2 ≤ re z ≤ 2` it is bounded, as `Γ_j` and `𝓜` are and `Γ_j L(·, χ)` is there the Mellin transform of the theta sum, bounded by the bounded transforms lemma. {lean lines 236-253}
6. The right line has the interpolation exponent `ω = (re s − 1/2) / (3/2)` at `s`, and `ω ≥ 6δ`, as `re s ≥ 1/2 + 9δ`. {lean lines 254-256}
7. As `L(s, χ) = 0`, `|Γ_j(s)|² = |Ψ(s)|`. As `1/2 ≤ re s ≤ 1`, `s` lies in the strip, so `|Ψ(s)| ≤ (C T^(4δ))^(1−ω) (C T^(−1))^ω` by the three-lines theorem. {lean lines 257-260}
8. This is `C T^(4δ(1 − ω) − ω)`, and `4δ(1 − ω) − ω ≤ −2δ` as `ω ≥ 6δ` and `δ > 0`. As `T ≥ 1`, it is at most `C T^(−2δ)`. {lean lines 261-268}

## About this proof
This is the analytic step behind the zero-density count for quadratic twists. A zero `s` of `L(s, χ)` makes `Ψ = Γ_j L 𝓜 − Γ_j²` equal to `−Γ_j(s)²`. When the theta tail is at most `T^(2δ)`, `Ψ` is at most a constant times `T^(4δ)` on the line `re z = 1/2`, and at most a constant times `1/T` on `re z = 2`, where the mollifier nearly inverts `L`. The three-lines theorem interpolates, and the weight `ω ≥ 6δ` of the right line pulls the bound down to `C T^(−2δ)`. The constant `C` depends only on `j`. Its user, `New.eventually_rpow_lt_thetaTailIntegral`, combines it with a lower bound for `|Γ_j|` on a rectangle to show that, for large `T`, a zero in the box forces `J(χ, T) > T^(2δ)`.

## Not opened
- The proofs of the bounds on the two lines, of the theta-sum bound and its Mellin transform, and of the bounded-transform and holomorphy lemmas.
- The three-lines theorem and the entirety of `L(s, χ)` for `χ ≠ 1`, from Mathlib.
