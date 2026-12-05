## What this proof uses
- Standing assumptions: admissible filling data `S` for a unitary group over a CM field `E` with a CM type and Weil data, size parameter `b ≥ 1000`; `Ḡ` its finite group, one factor `Ḡ_i` per level prime `p_i`, `i = 0, 1`. {lean New.Filling} {lean New.Filling.IsAdmissible}
- The representation: `ρ` is a unitary representation of `Ḡ` on a finite-dimensional complex inner product space `V`, and `ρ_i` its restriction to `Ḡ_i`; `P` is a linear map to `V` from the source, of dimension `D_X`. {lean New.Filling.sourceDim}
- Amplitude blocks (`HasAmplitudeBlocks`, 4.4.633): the block `(c, c′)` of `P_s = P* ρ(s) P` is the conjugate of the sum of amplitudes over the rational `γ` with `h_c⁻¹ γ h_c′` integral of reduction `s`, divided by the covolume `ν > 0`. {lean New.Filling.HasAmplitudeBlocks}
- Bessel translates: `r_ψ(s)` is the operator on the source with the same blocks, summed only over the `γ` in the Bessel subgroup. {lean New.Filling.besselTranslate}
- Central idempotents (`IsCentralProj`): `x` in the group algebra is idempotent and its coefficients form a class function. Projections (4.4.632): in a unitary representation such an `x` acts as an orthogonal projection. {lean New.IsCentralProj} {lean New.IsCentralProj.isSymmetricProjection}
- The group algebra: `x` acts as `Σ_t x(t) ρ(t)`. {lean New.asAlgebraHom_eq_sum}
- Hilbert–Schmidt norm: `‖A‖` is the norm of the vector of values of `A` on an orthonormal basis; `‖A‖² = tr(A* A)` and `⟨A, B⟩ = tr(A* B)`; the identity of the source has `‖1‖² = D_X`. {lean New.hilbertSchmidtNorm} {lean New.hilbertSchmidtNorm_sq_eq_trace} {lean New.inner_hilbertSchmidtVector} {lean New.Filling.hilbertSchmidtNorm_one_sq_eq_sourceDim}
- The remainder (4.4.655): with amplitude blocks and `ρ` unitary, for a central idempotent `x` of the group algebra of `Ḡ_i`, `‖Σ_t x(t) (P_t − r_ψ(t))‖² ≤ b⁻¹² D_X`, where `P_t = P* ρ_i(t) P`. {lean New.Filling.HasAmplitudeBlocks.hilbertSchmidtNorm_sum_smul_sub_besselTranslate_sq_le}
- The trace (4.4.667): if `x` is a central idempotent of the group algebra of `Ḡ_i` and `Re x(1) ≤ b⁻⁸/2`, the trace of `r_ψ(x) = Σ_t x(t) r_ψ(t)` has real part at most `b⁻⁴ D_X`. {lean New.Filling.re_sum_coeff_mul_trace_besselTranslate_le}

## Proof
1. Let `e = ρ_i(x)`, an orthogonal projection by projections, as `ρ` is unitary; let `P′ = Σ_t x(t) (P_t − r_ψ(t))`. {lean lines 1117-1122}
2. As `e` is self-adjoint and idempotent, `(eP)*(eP) = P* e P = Σ_t x(t) P_t`; taking traces, `‖eP‖² = Re tr r_ψ(x) + Re tr P′`. {lean lines 1123-1135}
3. The trace bounds `Re tr r_ψ(x)` by `b⁻⁴ D_X`. {lean lines 1136-1139}
4. As `tr P′ = ⟨1, P′⟩`, Cauchy–Schwarz gives `Re tr P′ ≤ ‖1‖ ‖P′‖`, so it suffices that `(‖1‖ ‖P′‖)² ≤ (b⁻⁴ D_X)²`. {lean lines 1140-1150}
5. The left side is `D_X ‖P′‖²`; the remainder bounds it by `D_X · D_X / b¹²`, which is at most `D_X · D_X / b⁸ = (b⁻⁴ D_X)²` as `b ≥ 1000`. {lean lines 1151-1158}
6. Adding the bounds of steps 3 and 5 gives `‖eP‖² ≤ 2 b⁻⁴ D_X`. {lean lines 1159-1159}

## About this proof
Since `ρ_i(x)` is an orthogonal projection, the squared Hilbert–Schmidt norm of `ρ_i(x) P` is the trace of `P* ρ_i(x) P`, and expanding `x` turns this into the sum of the blocks `x(t) P_t`. The amplitude blocks compare each `P_t` with the Bessel translate `r_ψ(t)`: the Bessel part is the trace of `r_ψ(x)`, which the trace lemma bounds using the hypothesis on `x(1)`, and the difference is a Hilbert–Schmidt remainder, bounded through Cauchy–Schwarz against the identity. Each part is at most `b⁻⁴ D_X`. Its user (4.4.670) applies it at each level prime to `1 − g_i`.

## Not opened
- The proofs of the remainder (4.4.655), the trace (4.4.667) and projections (4.4.632).
- The definitions of the amplitude sums, the Bessel subgroup and the Bessel translates, beyond the words above.
