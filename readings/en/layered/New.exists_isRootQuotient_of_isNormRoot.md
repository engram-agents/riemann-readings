## What this proof uses
- Standing assumptions: number fields `E ⊂ E′` with compatible CM types; `E′/E` a step for `μ`: `E` has a primitive `5040`-th root of unity, `E′` is CM, Galois of prime degree over `E` with an integer of trace `1`, and `μ` has open kernel, kills principal ideles, and kills an idele times its conjugate exactly for a principal idele times the norm of a finite idele of `E′`. {lean New.exists_isRootQuotient_of_isNormRoot} {lean New.IsStep} {lean New.CMTypeOver}
- Unitary groups: `U` and `G_f` hold the `n × n` matrices `g` with `gᴴ g = 1` over `E′` and over its finite adeles; `e` applies the inclusion entry by entry, and `σ` acts on both entry by entry, so `e(σ(ν)) = σ(e(ν))`. {lean New.U} {lean New.U.map} {lean New.Gf} {lean New.galoisGf} {lean New.adeleMap}
- Root quotients: a matrix `α` is a root quotient of a polynomial `w` at a unitary `γ` if `α w(γ)ᴴ = w(γ)`; if `w(γ)` is invertible, exactly one unitary `α` is, namely `w(γ) (w(γ)ᴴ)⁻¹`. {lean New.IsRootQuotient} {lean New.U.existsUnique_isRootQuotient}
- Norm roots: an adelic polynomial `w` is a norm root of `P` if, for each `γ ∈ G_f` with characteristic polynomial `P`, `det w(Λ)` is an idele whose norm to `E` is killed by `μ` for each square adelic `Λ` with `P(Λ) = 0`, and `γ` is a root quotient at `γ` of `w σ(w) ⋯ σ^([E′ : E] − 1)(w)`, `σ` acting on coefficients. {lean New.IsNormRoot} {lean New.kerCompNorm} {lean New.twistedNorm}
- Global completion: if `σ ≠ 1` and `w` is a norm root of the `σ`-fixed characteristic polynomial `P` of some `δ ∈ U`, then for some polynomials `w₀` over `E′` and `b` over its finite adeles, `ξ = w₀ σ(b) w` is invertible at `e(ν)` for each `ν ∈ U` with `P_ν = P`, and each root quotient of `ξ` at `e(ν)` is one of `b`. {lean New.exists_isUnit_aeval_and_isRootQuotient_le}
- Rules for root quotients: if `γ c = c γ′` with `c` unitary and a unitary `α` is a root quotient of `w` at `γ′`, then `c α c⁻¹` is one at `γ`; a ring map commuting with the involutions, applied to `γ`, a unitary `α` and the coefficients of `w`, preserves root quotients; and root quotients of two polynomials at `γ` multiply, in the same order, to one of their product. {lean New.U.isRootQuotient_conj} {lean New.U.isRootQuotient_map} {lean New.IsRootQuotient.mul}
- Matrices: a ring map applied to the entries of `w(Λ)` gives the mapped polynomial at the mapped matrix; and a square matrix is invertible if its image under a ring map reflecting units (a local homomorphism) is. {lean New.map_aeval_matrix} {lean New.isUnit_of_mapMatrix}

## Proof
1. Let `e` be the inclusion, `σ` act on `U`, and `P_ν` be the characteristic polynomial of `ν`; then `e(σ(ν)) = σ(e(ν))`. {lean lines 527-529}
2. For each `P` in `C` that is some `P_δ`, the global completion gives `w₀(P)` and `b(P)` with `ξ = w₀ σ(b) z(P)` invertible at every `e(ν)` with `P_ν = P`, and its root quotients there among those of `b`. {lean lines 530-542}
3. `ξ(e(ν))` is a product of commuting matrices, so each factor is invertible; mapping the entries back, `w₀(P_ν)` is invertible at `ν` over `E′`. {lean lines 543-553}
4. Let `A(ν)` and `B(ν)` be the unique root quotients of `w₀(P_ν)` at `ν` and of `ξ` at `e(ν)`. A conjugate `ν′` has `P_ν′ = P_ν`, and conjugating a root quotient gives one at `ν′`, so uniqueness gives the conjugation rule. {lean lines 554-563}
5. For `δ σ(ν) = ν δ`, let `r` be the root quotient of `z(P_ν)` at `e(ν)`; `e(δ) σ(B(ν)) e(δ)⁻¹` is one of `σ(b)`. Multiplying, uniqueness gives `e(A(ν)) e(δ) σ(B(ν)) e(δ)⁻¹ r = B(ν)`, which rearranges to the claim. {lean lines 564-577}

## About this proof
This attaches to each rational `ν` the data `A(ν)`, `B(ν)` that make `r⁻¹ e(δ)` the twisted conjugate of `e(A(ν) δ)` by `B(ν)`. Both are root quotients, of a rational polynomial and of a global completion of the norm root, so uniqueness of root quotients makes them depend only on `ν` and move with conjugation. The relation then comes from multiplying the root quotients of the three factors of the completion. Its user is `exists_isMatchingRoots`.

## Not opened
- The proofs of the global completion, of the rules for root quotients and of the matrix lemmas.
- The definitions of steps, norm roots and the twisted norm, beyond the words above.
