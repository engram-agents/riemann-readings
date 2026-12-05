## What this proof uses
- Standing assumptions: parameters `P` with `K = ℚ(√−d)`, a level `s` with field `E = K(ζ)` and infinite places `Φ` (1.3.20, 1.3.21); finite index sets `n`, `n′`, and the space `V` of maps between the standard hermitian spaces of ranks `n` and `n′` over `E`. {lean New.Parameters.norm_jet_le_of_isVacuumCombination} {lean New.Parameters.E} {lean New.Parameters.Φ}
- Vacuum combinations (3.1.23): `f = Σ_ξ r_ξ ℋ_f(ξ) Θ₀`, a finite sum of finite Heisenberg translates of the integral vacuum `Θ₀` of `V` (2.4.67), with `Σ_ξ ‖τ(r_ξ)‖ ≤ B` for every automorphism `τ` of `ℂ`; `ℋ_f(ξ)` is a root of unity times the Heisenberg operator `ℋ(ξ)`. {lean New.Parameters.IsVacuumCombination} {lean New.Parameters.intVacuum}
- Conjugate growth (3.1.16): `Q` has it for `σ`, `T`, `L`, `w`, `A` if `‖σ Q(z)‖ ≤ A exp(w + L R)` whenever `Σ_i ‖σ z_i‖² ≤ T (2L + 2) R`. {lean New.HasConjugateGrowth}
- The jets: the Taylor series at `0` of the theta function of a datum at scale `c · jetScale` (2.4.9), and its jet along `Q`, the value at `0` of `Q(∂)` applied to it; `Ω` is the real number of 1.3.22. {lean New.Parameters.jetScale} {lean New.Parameters.bigOmega}
- The size factor (3.1.26, 3.1.27): `jetSizeBound B L w = B · 𝒞`, with `𝒞 = exp(c_P (q₁ |n′ × n| + 1)² + w) (2L + 2)^(|Φ| |n′| |n|)` and `c_P` the constant of 1.3.56. {lean New.Parameters.jetSizeBound} {lean New.Parameters.jetSizeBound_eq} {lean New.Parameters.constantBound}
- Conjugates over `K` (2.4.74): for every automorphism `σ` of `ℂ` there is one over `K` that gives every complex number the same norm after conjugation. {lean New.Parameters.exists_algEquiv_norm_eq}
- The characters (3.1.28): for automorphic characters `χ`, `χ′` of `E` with a weight, every conjugate over `K` of the value of the pair character at finite points `g`, `h` has norm one. {lean New.Parameters.norm_map_pairChar}
- Cauchy's estimate for one translate (3.1.22): for `σ` over `K`, `‖σ c‖²/Ω ≤ T`, `A ≥ 0` and `Q` of conjugate growth, the conjugate by `σ` of the jet along `Q` of `ℋ(ξ) ω(γ) Θ₀`, for a finite vector `ξ` and a finite point `γ`, has norm at most `𝒞 A`. {lean New.Parameters.norm_jet_translate_le}

## Proof
1. Replace `σ` by an automorphism over `K` with the same norms (2.4.74); the hypotheses on `c` and `Q` hold for it unchanged, and write `f = Σ_ξ r_ξ ℋ_f(ξ) Θ₀` with `Σ_ξ ‖σ(r_ξ)‖ ≤ B`. {lean lines 743-753}
2. For each `ξ`, the action of `(g, h)` is the pair character times `ω` at a finite point `γ`, and `ℋ_f(ξ)` moves past it as a root of unity times `ℋ(γ ξ)`: so the term is a scalar of norm one after conjugation (the character by 3.1.28, times a root of unity) times `ℋ(γ ξ) ω(γ) Θ₀`. {lean lines 754-768}
3. Cauchy's estimate (3.1.22) bounds the jet of each term by `𝒞 A`. {lean lines 769-769}
4. Summing, the conjugate of the jet of `f` has norm at most `Σ_ξ ‖σ(r_ξ)‖ 𝒞 A ≤ B 𝒞 A`, which is `jetSizeBound B L w · A`. {lean lines 770-777}

## About this proof
This lemma (3.1.29) gives archimedean bounds for every Galois conjugate of a jet of a theta function built from finitely many translates of the integral vacuum, moved by finite points of the dual pair. The bound is uniform in `σ` because the coefficients are controlled for every `σ` at once and the twisting characters and Heisenberg phases are roots of unity or characters of weight, whose conjugates keep norm one. All the analysis is in Cauchy's estimate for one translate (3.1.22); this proof only reduces to it term by term. Its sibling 3.1.33 bounds the Schur matrices of the jets.

## Not opened
- The proofs of Cauchy's estimate for one translate (3.1.22), of the conjugates over `K` (2.4.74) and of the norm of the pair character (3.1.28).
- The definitions of the Weil representation of the dual pair, the Heisenberg operators, the theta function and its Taylor series, beyond the words above.
