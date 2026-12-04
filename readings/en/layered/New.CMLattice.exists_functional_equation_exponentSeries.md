## What this proof uses
- Standing assumptions: a prime `d ≡ 7` mod `8`; a CM curve `C` for `ℚ(√−d)`; a prime `p` with an embedding `ιₚ : ℂ → ℂ_p`; `𝒪` the integers of `ℂ_p`. {lean New.CMLattice} {lean New.PrimeSevenModEight} {lean New.PadicPlace} {lean New.valRingCp}
- The hypotheses: `p` does not split in `ℚ(√−d)`, that is, the Legendre symbol `(p / d)` is not `1`; `‖ϖ‖ = p^(−ρ_p)`; and `T(ϖ z) = ϖ Y(z)` for a series `Y` with coefficients in `𝒪`, where `T` is the formal parameter. {lean New.CMLattice.exists_functional_equation_exponentSeries} {lean New.chiK} {lean New.CMLattice.formalParam} {lean New.seriesToCp}
- The conclusion: some `λ ∈ 𝒪` has `‖(1 − π_p^n / q_p) [z^n] Ξ₁ − λ [z^n] Y^(i₀)‖ ≤ ‖π_p‖` for every `n`. {lean New.CMLattice.exists_functional_equation_exponentSeries}
- The numbers of `p`: `π_p` is `√−d` if `p = d` and `p` otherwise, read in `ℂ_p` by `ιₚ`; `q_p` is `p` if `p = d` and `p²` if `p` is inert; `i₀` is `2` if `p = d` and `p + 1` otherwise; `ρ_p` is `1/(2p − 2)` if `p = d` and `1/(p² − 1)` if `p` is inert, so that `‖π_p‖ = (p^(−ρ_p))^(q_p − 1)`. {lean New.piPrime} {lean New.primeNorm} {lean New.leastFlatDegree} {lean New.varpiValuation}
- The exponent: `g^♭` is the part of `g = −log θ` in the degrees `≡ p + 1` mod `q_p − 1`, `θ` the theta function of `C`; and `Ξ₁(z) = −g^♭(ϖ z) / c_ϖ`, with `c_ϖ = ϖ^(p+1) / p`. {lean New.CMLattice.negLogThetaPart} {lean New.CMLattice.exponentSeries}
- The Frobenius congruence (`exists_smul_rescale_negLogThetaPart_sub_rescale_eq`): for non-split `p`, `‖ϖ‖ ≤ p^(−ρ_p)` and `Y` as above, `f(z) = g^♭(ϖ z)` has `q_p f(z) − f(π_p z) = π_p ϖ^(i₀) (λ′ Y^(i₀) + ϖ^(q_p − 1) R)` for some `λ′ ∈ 𝒪` and some series `R` with coefficients in `𝒪`. {lean New.CMLattice.exists_smul_rescale_negLogThetaPart_sub_rescale_eq}
- A unit factor: for non-split `p`, `ϖ ≠ 0` and `‖ϖ‖^(q_p − 1) = ‖π_p‖`, the number `π_p ϖ^(i₀) / (q_p c_ϖ)` has norm one. {lean New.norm_piPrime_mul_pow_leastFlatDegree_div}
- Norms: `‖π_p‖ = (p^(−ρ_p))^(q_p − 1)`; a number of norm `p^r` is not `0`; and `q_p > 1`. {lean New.norm_piPrime_eq_rpow_pow} {lean New.ne_zero_of_norm_eq_rpow} {lean New.one_lt_primeNorm}

## Proof
1. `p`, `q_p` and `ϖ` are not `0`, and `‖ϖ‖^(q_p − 1) = ‖π_p‖`. {lean lines 358-364}
2. The Frobenius congruence gives `λ′` and `R` with `q_p f(z) − f(π_p z) = π_p ϖ^(i₀) (λ′ Y^(i₀) + ϖ^(q_p − 1) R)`. {lean lines 365-368}
3. Let `u = −π_p ϖ^(i₀) / (q_p c_ϖ)`, of norm one by the unit factor, and take `λ = u λ′`. {lean lines 369-371}
4. Fix `n`; as `[z^n] f(π_p z) = π_p^n [z^n] f`, the coefficient of `z^n` reads `(q_p − π_p^n) [z^n] f = π_p ϖ^(i₀) (λ′ [z^n] Y^(i₀) + ϖ^(q_p − 1) [z^n] R)`. {lean lines 372-376}
5. Dividing by `−q_p c_ϖ` gives `(1 − π_p^n / q_p) [z^n] Ξ₁ − λ [z^n] Y^(i₀) = u ϖ^(q_p − 1) [z^n] R`. {lean lines 377-381}
6. That has norm `‖π_p‖ ‖[z^n] R‖`, at most `‖π_p‖` as `R` has coefficients in `𝒪`. {lean lines 382-385}

## About this proof
This is Step 2 of the file: the Frobenius congruence becomes a functional equation for the exponent `Ξ₁`, coefficient by coefficient, modulo `π_p`. The congruence says that `q_p f(z) − f(π_p z)` is `π_p ϖ^(i₀)` times an integral series that is `λ′ Y^(i₀)` up to a multiple of `ϖ^(q_p − 1)`. Dividing by `−q_p c_ϖ` turns its left side into `(1 − π_p^n / q_p)` times the coefficients of `Ξ₁`. The valuation `ρ_p` of `ϖ` is chosen so that `π_p ϖ^(i₀) / (q_p c_ϖ)` is a unit and `ϖ^(q_p − 1)` has the norm of `π_p`. Its users, `exists_seriesToCp_eq_exponentSeries_of_inert` and `exists_seriesToCp_eq_exponentSeries_of_ramified`, solve the equation degree by degree, as Step 3.

## Not opened
- The proofs of the Frobenius congruence, the unit factor and the three facts on norms.
- The definitions of the theta function, `−log θ`, the formal parameter, the part in a congruence class of degrees, and `ℂ_p`, beyond the words above.
