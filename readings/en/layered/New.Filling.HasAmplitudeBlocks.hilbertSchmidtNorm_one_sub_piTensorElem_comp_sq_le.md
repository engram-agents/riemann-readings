## What this proof uses
- Standing assumptions: admissible filling data `S` for a unitary group over a CM field `E` with a CM type and Weil data, size parameter `b ≥ 1000`; `Ḡ` its finite group, one factor `Ḡ_i` per level prime `p_i`, `i = 0, 1`; a representation `ρ` of `Ḡ` on a finite-dimensional complex inner product space `V`; a linear map `P` to `V` from the source, of dimension `D_X`. {lean New.Filling.HasAmplitudeBlocks.hilbertSchmidtNorm_one_sub_piTensorElem_comp_sq_le} {lean New.Filling} {lean New.Filling.IsAdmissible} {lean New.WeilData} {lean New.Filling.ResidueGL} {lean New.Filling.sourceDim}
- The hypotheses: `ρ` is unitary, `P` has amplitude blocks, and for `i = 0, 1`, `g_i` is a central idempotent of the group algebra of `Ḡ_i` such that the coefficient of `1 − g_i` at `1` has real part at most `b⁻⁸/2`. {lean New.Filling.HasAmplitudeBlocks.hilbertSchmidtNorm_one_sub_piTensorElem_comp_sq_le}
- Amplitude blocks: the block `(c, c')` of `P_s = P* ρ(s) P` is the conjugate of `A(c, s, c')/ν`, with `ν > 0` the unipotent covolume and `A(c, s, c')` the sum, over rational `γ` with `h_c⁻¹ γ h_{c'}` integral of reduction `s`, of an integral of `W(y) ⊗ W(γ⁻¹y)*` against cutoffs. {lean New.Filling.HasAmplitudeBlocks}
- Central idempotents: an element of a complex group algebra that is idempotent and whose coefficients form a class function; if `x` is one, so is `1 − x`. The tensor product `e₀ = g₀ ⊗ g₁` in `ℂ[Ḡ]` has coefficient `g₀(s₀) g₁(s₁)` at `s = (s₀, s₁)`, and the tensor of products is the product of the tensors. {lean New.IsCentralProj} {lean New.IsCentralProj.one_sub} {lean New.piTensorElem}
- Group algebra actions: `ρ(x) = ∑_s x(s) ρ(s)` for `x` in the group algebra; this is an algebra homomorphism, so `ρ(x x′) = ρ(x) ρ(x′)`. {lean New.asAlgebraHom_eq_sum}
- One factor at a time: for `x` in the group algebra of `Ḡ_i`, the tensor product with `x` in place `i` and `1` in the other place acts through `ρ` as `x` acts through `ρ_i`, the restriction of `ρ` to `Ḡ_i`. {lean New.asAlgebraHom_piTensorElem_mulSingle}
- Projections (4.4.632): in a unitary representation of a finite group, a central idempotent acts as an orthogonal projection. {lean New.IsCentralProj.isSymmetricProjection}
- One prime (4.4.668): with amplitude blocks and `ρ` unitary, if `x` is a central idempotent of the group algebra of `Ḡ_i` and the real part of its coefficient at `1` is at most `b⁻⁸/2`, then `‖ρ_i(x) P‖² ≤ 2 b⁻⁴ D_X` in Hilbert–Schmidt norm. {lean New.Filling.HasAmplitudeBlocks.hilbertSchmidtNorm_asAlgebraHom_comp_sq_le} {lean New.hilbertSchmidtNorm}
- Product of projections (4.1.30): for an orthogonal projection `Π` of a finite-dimensional complex inner product space, a linear map `Ψ` of the same space and a linear map `Ξ` into it from another such space, `‖(1 − Π Ψ) Ξ‖² ≤ ‖(1 − Π) Ξ‖² + ‖(1 − Ψ) Ξ‖²` in Hilbert–Schmidt norm. {lean New.hilbertSchmidtNorm_one_sub_mul_comp_sq_le}

## Proof
1. As `g₀ ⊗ g₁` is the product of `g₀ ⊗ 1` and `1 ⊗ g₁` and `ρ` is multiplicative on the group algebra, one factor at a time gives `ρ(e₀) = ρ₀(g₀) ρ₁(g₁)`. {lean lines 1194-1200}
2. As `g₀` is a central idempotent and `ρ₀` is unitary, `ρ₀(g₀)` is an orthogonal projection, by projections. {lean lines 1201-1202}
3. For `i = 0, 1`, `1 − g_i` is a central idempotent whose coefficient at `1` has real part at most `b⁻⁸/2`, and `ρ_i(1 − g_i) = 1 − ρ_i(g_i)`; so one prime gives `‖(1 − ρ_i(g_i)) P‖² ≤ 2 b⁻⁴ D_X`. {lean lines 1203-1205}
4. Product of projections with `Π = ρ₀(g₀)`, `Ψ = ρ₁(g₁)` and `Ξ = P` bounds `‖(1 − ρ(e₀)) P‖²` by the sum of the two bounds of step 3, `4 b⁻⁴ D_X`. {lean lines 1206-1210}

## About this proof
The operator `ρ(e₀)` is the product of the actions of `g₀` and `g₁`, one for each level prime. What a product of two maps misses of `P` is, in squared norm, at most the sum of what each misses, as long as the first is an orthogonal projection; here it is, since `g₀` is a central idempotent and `ρ₀` is unitary. Each factor misses at most `2 b⁻⁴ D_X`: this is the one-prime bound, applied to `1 − g_i`, whose coefficient at `1` is small by hypothesis. The two bounds add to `4 b⁻⁴ D_X`. Its user, good forms (4.4.671), combines it with the near isometry of `P`.

## Not opened
- The proofs of one prime (4.4.668), projections (4.4.632), product of projections (4.1.30) and one factor at a time.
- The definitions of the filling data, the classes `c`, `c′` and their representatives `h_c`, the Bessel function `W`, the cutoffs and the amplitudes, beyond the words above.
