## What this proof uses
- Standing assumptions: a prime `d ≡ 7` mod `8`; a CM curve `C` for `ℚ(√−d)`, with its chosen point of order two; a prime `p` with an embedding `ιₚ : ℂ → ℂ_p`; `𝒪` the integers of `ℂ_p`; all series are power series in `z` over `ℂ_p`. {lean New.CMLattice} {lean New.PrimeSevenModEight} {lean New.PadicPlace} {lean New.valRingCp}
- The hypothesis: `p` does not split in `ℚ(√−d)`, that is, the Legendre symbol `(p / d)` is not `1`. {lean New.CMLattice.exists_smul_negLogThetaPart_sub_rescale_eq} {lean New.chiK}
- The numbers of `p`: `π_p` is `√−d` if `p = d` and `p` otherwise, read in `ℂ_p` by `ιₚ`; `q_p` is `p` if `p = d` and `p²` if `p` is inert; `i₀` is `2` if `p = d` and `p + 1` otherwise. {lean New.piPrime} {lean New.primeNorm} {lean New.leastFlatDegree} {lean New.ramified_or_inert}
- Integral series in `y`: `y` is the Taylor series in `z` over `ℂ_p` of the coordinate `y` of `C`, and `𝒪[[y]]` the series in `y` with coefficients in `𝒪`; the formal parameter `T` is the part of `y` in the degrees `≡ 1` mod `q_p − 1`. {lean New.CMLattice.integralSeriesRing} {lean New.CMLattice.translatedY} {lean New.CMLattice.formalParam}
- Parts in a class of degrees: the part of a series in one class of degrees modulo a number keeps its coefficients in those degrees and puts `0` in the others. {lean New.congruencePart}
- The series `g` and `g^♭`: `g = −log θ`, `θ` the theta function of `C`, and `g^♭` its part in the degrees `≡ p + 1` mod `q_p − 1`. {lean New.CMLattice.negLogTheta} {lean New.CMLattice.negLogThetaPart}
- The conclusion (2.3.40): `q_p g^♭(z) − g^♭(π_p z) = π_p (λ T^(i₀) + T^(i₀ + q_p − 1) H)` for some `λ ∈ 𝒪` and `H ∈ 𝒪[[y]]`. {lean New.CMLattice.exists_smul_negLogThetaPart_sub_rescale_eq}
- The Frobenius congruence for `g`: for non-split `p`, `q_p g(z) − g(π_p z) = π_p Q` for some `Q ∈ 𝒪[[y]]`. {lean New.CMLattice.exists_negLogTheta_frobenius_congruence}
- Splitting a part in `𝒪[[y]]`: for `i < q_p − 1` and `Q ∈ 𝒪[[y]]`, the part of `Q` in the degrees `≡ i` mod `q_p − 1` is `λ T^i + T^(i + q_p − 1) H` for some `λ ∈ 𝒪` and `H ∈ 𝒪[[y]]`. {lean New.CMLattice.exists_congruencePart_eq_smul_formalParam_pow_add}
- The degree `i₀`: for non-split `p`, `i₀ < q_p − 1` and `p + 1 ≡ i₀` mod `q_p − 1`. {lean New.leastFlatDegree_lt} {lean New.add_one_modEq_leastFlatDegree}

## Proof
1. The Frobenius congruence for `g` gives `Q ∈ 𝒪[[y]]` with `q_p g(z) − g(π_p z) = π_p Q`. {lean lines 287-290}
2. As `i₀ < q_p − 1`, splitting a part writes the part of `Q` in the degrees `≡ i₀` mod `q_p − 1` as `λ T^(i₀) + T^(i₀ + q_p − 1) H`, with `λ ∈ 𝒪` and `H ∈ 𝒪[[y]]`; these are the `λ` and `H` of the claim. {lean lines 291-293}
3. As `p + 1 ≡ i₀` mod `q_p − 1`, the degrees `≡ p + 1` are the degrees `≡ i₀`, so `g^♭` is the part of `g` in the degrees `≡ i₀`. {lean lines 294-297}
4. It remains to compare coefficients in each degree `ν`. In degree `ν`, step 1 reads `q_p a_ν − π_p^ν a_ν = π_p b_ν`, with `a_ν`, `b_ν` the coefficients of `g` and `Q`. {lean lines 298-302}
5. For `ν ≡ i₀` the left side of the claim has coefficient `q_p a_ν − π_p^ν a_ν` and the right side `π_p b_ν`, by steps 2 and 3; for the other `ν` both are `0`. {lean lines 303-307}

## About this proof
The Frobenius congruence holds for all of `g`, and every operation in it acts on each degree alone: multiplying by `q_p`, substituting `π_p z` (which multiplies the coefficient of degree `ν` by `π_p^ν`) and multiplying by `π_p`. So it holds again for the part of each series in one class of degrees. The work is then the shape of the part of `Q`: as `i₀ < q_p − 1`, that part is `λ T^(i₀)` plus terms carrying `T^(i₀ + q_p − 1)`. Its user, the congruence after a change of variable (2.3.41, `exists_smul_rescale_negLogThetaPart_sub_rescale_eq`), substitutes `z ↦ ϖ z` into this one, for a scalar `ϖ ∈ ℂ_p`.

## Not opened
- The proofs of the Frobenius congruence for `g`, of splitting a part in `𝒪[[y]]`, and of the two facts about `i₀`.
- The definitions of the theta function, `−log θ`, the coordinate `y` and `ℂ_p`, beyond the words above.
