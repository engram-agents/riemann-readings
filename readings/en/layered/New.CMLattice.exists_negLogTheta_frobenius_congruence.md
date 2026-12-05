## What this proof uses
- Standing assumptions: a prime `d ≡ 7` mod `8`; a CM curve `C` for `ℚ(√−d)`, with its chosen point of order two; a prime `p` with an embedding `ιₚ : ℂ → ℂ_p`; `𝒪` the integers of `ℂ_p`; all series are power series in `z` over `ℂ_p`. {lean New.CMLattice} {lean New.PrimeSevenModEight} {lean New.PadicPlace} {lean New.valRingCp}
- The hypothesis: `p` does not split in `ℚ(√−d)`, that is, the Legendre symbol `(p / d)` is not `1`. {lean New.CMLattice.exists_negLogTheta_frobenius_congruence} {lean New.chiK}
- The numbers of `p`: `π_p` is `√−d` if `p = d` and `p` otherwise, and `π_p ≠ 0`; `q_p` is `p` if `p = d` and `p²` if `p` is inert. Write `π = ιₚ(π_p)`. {lean New.piPrime} {lean New.primeNorm} {lean New.piPrime_ne_zero}
- Integral series in `y`: `y` is the Taylor series in `z` over `ℂ_p` of the coordinate `y` of `C` at its chosen point of order two, and `𝒪[[y]]` the series in `y` with coefficients in `𝒪`. As `y = z + ⋯`, `y` is a series generator of `𝒪[[y]]`. {lean New.CMLattice.integralSeriesRing} {lean New.CMLattice.translatedY} {lean New.IsSeriesGenerator} {lean New.CMLattice.isSeriesGenerator_translatedY}
- The series `g`: `g = −log θ`, `θ` the theta function of `C`, and `g(0) = 0`; for any `s` and `δ`, `s g(z) − g(δ z)` then has constant term `0`. {lean New.CMLattice.negLogTheta} {lean New.CMLattice.constantCoeff_negLogTheta} {lean New.constantCoeff_smul_sub_rescale}
- The exponential: `exp f` is the exponential series with `f` substituted, for `f` without constant term; if `θ(δ z) = θ(z)^n u`, then `exp(n g(z) − g(δ z)) = u`. {lean New.expSubst} {lean New.CMLattice.expSubst_smul_negLogTheta_sub_rescale_eq}
- The Frobenius congruence for `θ` (2.3.12): for non-split `p`, `θ(π z) = θ(z)^(q_p) (1 + π H)` for some `H ∈ 𝒪[[y]]`. {lean New.CMLattice.exists_rescale_theta_eq_pow_mul_one_add_smul}
- The size of `π` (2.3.5): for non-split `p`, `|π| ≤ p^(−1/(p − 1))`, as `p ≥ 3` (the prime `2` splits) and `π_p` has valuation at least `1/2`. {lean New.norm_piPrime_le_rpow}
- Integrality through `exp`: let `B = 𝒪[[T]]` for a series generator `T`, `c ≠ 0` with `|c| ≤ p^(−1/(p − 1))`, and `G(0) = 0`. If `exp(c G) = 1 + c H` with `H ∈ B`, then `G ∈ B`. {lean New.IsSeriesGenerator.mem_of_expSubst_smul_eq}

## Proof
1. Write `π = ιₚ(π_p)`. {lean lines 261-261}
2. By the Frobenius congruence for `θ` (2.3.12), `θ(π z) = θ(z)^(q_p) (1 + π H)` for some `H ∈ 𝒪[[y]]`. {lean lines 262-264}
3. `π ≠ 0`, as `π_p ≠ 0` and the ring map `ιₚ` from the field `ℂ` is injective. {lean lines 265-265}
4. Let `G = π⁻¹ (q_p g(z) − g(π z))`, so that `π G = q_p g(z) − g(π z)`. {lean lines 266-268}
5. `G` has constant term `0`, as `g(0) = 0`. {lean lines 269-270}
6. By step 4, step 2 and the exponential lemma, `exp(π G) = exp(q_p g(z) − g(π z)) = 1 + π H`. {lean lines 271-272}
7. Integrality through `exp`, from `π ≠ 0` (step 3), `|π| ≤ p^(−1/(p − 1))` (2.3.5), `G(0) = 0` (step 5), `H ∈ 𝒪[[y]]`, `exp(π G) = 1 + π H` (step 6) and `y` a series generator of `𝒪[[y]]`, gives `G ∈ 𝒪[[y]]`; take `Q = G`, with the equation of step 4. {lean lines 273-274}

## About this proof
This is the Frobenius congruence 2.3.12 taken through the logarithm. That congruence says `θ(π z) / θ(z)^(q_p) = 1 + π H` with `H` integral, where `π` is `π_p` read in `ℂ_p`, and `g = −log θ` turns the quotient into `exp(q_p g(z) − g(π z))`. A logarithm need not keep integrality, but here `π` is small: `|π| ≤ p^(−1/(p − 1))`, the bound the integrality lemma needs, so `exp(π G) = 1 + π H` with `H` integral forces `G` integral. Its user is 2.3.40, which takes the part of `Q` in one class of degrees.

## Not opened
- The proofs of 2.3.12, 2.3.5 and the integrality lemma.
- The theta function, the Weierstrass function and the coordinate `y` of `C`, beyond the words above.
