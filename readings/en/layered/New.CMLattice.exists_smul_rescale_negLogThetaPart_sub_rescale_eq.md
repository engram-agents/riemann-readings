## What this proof uses
- Standing assumptions: a prime `d ≡ 7` mod `8`; a CM curve `C` for `ℚ(√−d)`, with its chosen point of order two; a prime `p` with an embedding `ιₚ : ℂ → ℂ_p`; `𝒪` the integers of `ℂ_p`; all series are power series in `z` over `ℂ_p`. {lean New.CMLattice} {lean New.PrimeSevenModEight} {lean New.PadicPlace} {lean New.valRingCp}
- The hypotheses: `p` does not split in `ℚ(√−d)`, that is, the Legendre symbol `(p / d)` is not `1`; `ϖ ∈ ℂ_p` with `‖ϖ‖ ≤ p^(−ρ_p)`; and `T(ϖ z) = ϖ η(z)` for a series `η` with coefficients in `𝒪`, where `T` is the formal parameter. {lean New.CMLattice.exists_smul_rescale_negLogThetaPart_sub_rescale_eq} {lean New.chiK} {lean New.seriesToCp}
- The numbers of `p`: `π_p` is `√−d` if `p = d` and `p` otherwise, read in `ℂ_p` by `ιₚ`; `q_p` is `p` if `p = d` and `p²` if `p` is inert; `i₀` is `2` if `p = d` and `p + 1` otherwise; `ρ_p` is `1/(2p − 2)` if `p = d` and `1/(p² − 1)` if `p` is inert. {lean New.piPrime} {lean New.primeNorm} {lean New.leastFlatDegree} {lean New.varpiValuation}
- Integral series in `y`: `y` is the Taylor series in `z` over `ℂ_p` of the coordinate `y` of `C`, and `𝒪[[y]]` the series in `y` with coefficients in `𝒪`; the formal parameter `T` is the part of `y` in the degrees `≡ 1` mod `q_p − 1`. {lean New.CMLattice.integralSeriesRing} {lean New.CMLattice.translatedY} {lean New.CMLattice.formalParam}
- The part `g^♭`: the part of `g = −log θ` in the degrees `≡ p + 1` mod `q_p − 1`, `θ` the theta function of `C`. {lean New.CMLattice.negLogThetaPart}
- The Frobenius congruence for `g^♭` (2.3.40): for non-split `p`, `q_p g^♭(z) − g^♭(π_p z) = π_p (λ T^(i₀) + T^(i₀ + q_p − 1) H)` for some `λ ∈ 𝒪` and `H ∈ 𝒪[[y]]`. {lean New.CMLattice.exists_smul_negLogThetaPart_sub_rescale_eq}
- Integral rescaling: if `H ∈ 𝒪[[y]]` and `‖ϖ‖ ≤ p^(−ρ_p)`, then `H(ϖ z)` has coefficients in `𝒪`. {lean New.CMLattice.rescale_mem_range_seriesToCp}
- The conclusion (2.3.41): `ψ(z) = g^♭(ϖ z)` has `q_p ψ(z) − ψ(π_p z) = π_p ϖ^(i₀) (λ η^(i₀) + ϖ^(q_p − 1) R)` for some `λ ∈ 𝒪` and some series `R` with coefficients in `𝒪`. {lean New.CMLattice.exists_smul_rescale_negLogThetaPart_sub_rescale_eq}

## Proof
1. The Frobenius congruence for `g^♭` gives `λ ∈ 𝒪` and `H ∈ 𝒪[[y]]` with `q_p g^♭(z) − g^♭(π_p z) = π_p (λ T^(i₀) + T^(i₀ + q_p − 1) H)`. {lean lines 324-330}
2. As `‖ϖ‖ ≤ p^(−ρ_p)`, integral rescaling makes `H(ϖ z)` a series over `𝒪`. Take `R = η^(i₀ + q_p − 1) H(ϖ z)`. {lean lines 331-333}
3. Substituting `z ↦ ϖ z` commutes with `z ↦ π_p z`, so the left side is that of the congruence for `g^♭`, at `ϖ z`. {lean lines 334-336}
4. As `T(ϖ z) = ϖ η(z)`, it equals `π_p (λ (ϖ η)^(i₀) + (ϖ η)^(i₀ + q_p − 1) H(ϖ z))`. {lean lines 337-339}
5. Taking out `ϖ^(i₀)` leaves `π_p ϖ^(i₀) (λ η^(i₀) + ϖ^(q_p − 1) η^(i₀ + q_p − 1) H(ϖ z))`, which is the claim with this `R`. {lean lines 340-342}

## About this proof
This is the Frobenius congruence for `g^♭` after the change of variable `z ↦ ϖ z`. The bound on `‖ϖ‖` keeps `H(ϖ z)` integral, and `T(ϖ z) = ϖ η` turns each power of `T` into a power of `ϖ` times a power of `η`. Every term beyond `λ η^(i₀)` then carries `ϖ^(q_p − 1)`, which has the norm of `π_p` when `‖ϖ‖ = p^(−ρ_p)`. Its user, the functional equation for the exponent (2.3.42, `exists_functional_equation_exponentSeries`), divides the congruence by `−q_p c_ϖ` with `c_ϖ = ϖ^(p+1) / p`.

## Not opened
- The proofs of the Frobenius congruence for `g^♭` and of integral rescaling.
- The definitions of the theta function, `−log θ`, the coordinate `y`, the part in a congruence class of degrees, and `ℂ_p`, beyond the words above.
