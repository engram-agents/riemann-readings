## What this proof uses
- Standing assumptions: admissible filling data `S` for a unitary group over a CM field `E` with a CM type and Weil data, size parameter `b ≥ 1000`; `Ḡ` its finite group, one factor per level prime `p₀`, `p₁`; a representation `ρ` of `Ḡ` on a finite-dimensional complex inner product space `V`; a linear map `P` to `V` from the source, of dimension `D_X`. {lean New.Filling.HasAmplitudeBlocks.isNearIsometry_piTensorElem_comp} {lean New.Filling} {lean New.Filling.IsAdmissible} {lean New.WeilData} {lean New.Filling.ResidueGL} {lean New.Filling.sourceDim}
- The hypotheses: `ρ` is unitary, `P` has amplitude blocks, and for `i = 0, 1`, `g_i` is a central idempotent of the group algebra of the factor of `Ḡ` above `p_i` such that the coefficient of `1 − g_i` at `1` has real part at most `b⁻⁸/2`. {lean New.Filling.HasAmplitudeBlocks.isNearIsometry_piTensorElem_comp}
- Amplitude blocks: the block `(c, c')` of `P_s = P* ρ(s) P` is the conjugate of `A(c, s, c')/ν`, with `ν > 0` the unipotent covolume and `A(c, s, c')` the sum, over rational `γ` with `h_c⁻¹ γ h_{c'}` integral of reduction `s`, of an integral of `W(y) ⊗ W(γ⁻¹y)*` against cutoffs. {lean New.Filling.HasAmplitudeBlocks}
- Central idempotents: an element of a complex group algebra that is idempotent and whose coefficients form a class function. The tensor product `e₀ = g₀ ⊗ g₁` in `ℂ[Ḡ]` has coefficient `g₀(s₀) g₁(s₁)` at `s`, and is again a central idempotent. {lean New.IsCentralProj} {lean New.piTensorElem} {lean New.IsCentralProj.piTensorElem}
- Projections (4.4.632): in a unitary representation of a finite group, a central idempotent acts as an orthogonal projection. {lean New.IsCentralProj.isSymmetricProjection}
- Near isometries (4.1.25): a map `A` from `X` is a near isometry with error `ε` if, for every subspace `U` of `X`, `‖A pr_U‖²` in Hilbert–Schmidt norm is at least the dimension of `U` minus `ε` times that of `X`, with `pr_U` the orthogonal projection onto `U`. {lean New.IsNearIsometry} {lean New.hilbertSchmidtNorm}
- From the defect (4.1.26): if `ε ≥ 0` and `‖A* A − 1‖²` is at most `ε²` times the dimension of `X`, then `A` is a near isometry with error `ε`. {lean New.isNearIsometry_of_hilbertSchmidtNorm_le}
- Projecting (4.1.31, 4.1.27): if `A` is a near isometry with error `ε` and an orthogonal projection `pr` has `‖(1 − pr) A‖²` at most `δ` times the dimension of `X`, then `pr A` is one with error `ε + δ`; and any larger error is allowed. {lean New.IsNearIsometry.proj_comp} {lean New.IsNearIsometry.mono}
- Near isometry (4.4.651): with amplitude blocks, over a field with a primitive `5040`-th root of unity, `‖P* P − 1‖² ≤ b⁻¹² D_X`; and the source has dimension `D_X` (4.4.669). {lean New.Filling.HasAmplitudeBlocks.hilbertSchmidtNorm_sub_one_sq_le} {lean New.Filling.finrank_source_eq_sourceDim}
- Both primes (4.4.670): with amplitude blocks, `ρ` unitary and `g₀`, `g₁` as in the hypotheses, `‖(1 − ρ(e₀)) P‖² ≤ 4 b⁻⁴ D_X`. {lean New.Filling.HasAmplitudeBlocks.hilbertSchmidtNorm_one_sub_piTensorElem_comp_sq_le}

## Proof
1. The filling data have `b ≥ 1000`. {lean lines 1236-1236}
2. By near isometry, `‖P* P − 1‖² ≤ b⁻¹² D_X ≤ (b⁻⁴)² D_X`, as `b ≥ 1`; so from the defect, `P` is a near isometry with error `b⁻⁴`. {lean lines 1237-1242}
3. By both primes, `‖(1 − ρ(e₀)) P‖² ≤ 4 b⁻⁴ D_X`. {lean lines 1243-1246}
4. As `e₀` is a central idempotent and `ρ` is unitary, `ρ(e₀)` is an orthogonal projection. {lean lines 1247-1248}
5. Projecting gives `ρ(e₀) P` the error `b⁻⁴ + 4 b⁻⁴ = 5 b⁻⁴`. {lean lines 1249-1249}

## About this proof
This is the good-forms bound: the projection `ρ(e₀)` keeps `P` almost an isometry. `P` itself is close to one, with `‖P* P − 1‖² ≤ b⁻¹² D_X`, and `ρ(e₀)` misses at most `4 b⁻⁴ D_X` of the squared norm of `P`, a bound that comes from the two level primes. A near isometry loses at most what a projection misses, so the errors add to `5 b⁻⁴`. For `U` the whole source, `‖ρ(e₀) P‖² ≥ (1 − 5 b⁻⁴) D_X`. Its user, 4.1.58 (`isNearIsometry_e₀_comp_scaledPoincare`), applies it to the scaled Poincaré map.

## Not opened
- The proofs of near isometry (4.4.651), both primes (4.4.670), projections (4.4.632) and the two near-isometry lemmas.
- The definitions of the filling data, the classes, the Bessel function and the amplitudes, beyond the words above.
