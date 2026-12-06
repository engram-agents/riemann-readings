## What this proof uses
- Standing assumptions: finite fields `𝔽 ⊆ 𝔽′` with `[𝔽′ : 𝔽]` prime; an algebraically closed field `K` over `𝔽′` and over `𝔽`, with the two maps from `𝔽` to `K` compatible; an injective multiplicative character `T : K → ℂ`. {lean New.shintani_lift_labelChar} {lean New.IsFaithfulMulChar}
- Labels: `c ∈ 𝔽[X]` is a label of degree `ϱ` if it is monic and squarefree of degree `ϱ` with `c(0) ≠ 0`; `Ξ_c` is the parabolic-induction product of Green's functions `τ_P` over the monic irreducible factors `P` of `c`. {lean New.IsLabel} {lean New.labelChar}
- Lifting: a class function `A` over `𝔽` lifts to `A′` over `𝔽′` by characters if for every `j` some `ℕ`-combination of characters of `GL_j(𝔽′) ⋊ Gal(𝔽′/𝔽)` descends both to `A` over `𝔽` and to `A′` over `𝔽′`. {lean New.Lift} {lean New.HasCommonLift}
- Induction on labels: a property of polynomials that holds for `1` and passes from any `c` to `P c`, for `P` monic irreducible with `P(0) ≠ 0` and a root in `K`, holds for every label. {lean New.IsLabel.induction_irreducible_mul}
- Products: if `A` lifts to `A′` and `B` to `B′`, then the parabolic-induction product `A B` lifts to `A′ B′`. {lean New.Lift.mul}
- Rank parts: if one combination descends to `A` and `A′` on `GL_j`, then the rank-`j` parts of `A` and `A′` form a lift. {lean New.Lift.rankPart_of_hasCommonLift}
- Determinants: for characters `χ` of `𝔽` and `χ′` of `𝔽′` whose names under `T` agree, that is, the name of `χ′` is the image in `𝔽′` of the name of `χ`, `χ ∘ det` lifts to `χ′ ∘ det`; the trivial characters are such a pair. {lean New.lift_detChar}
- Rank one (the case of the trivial character): `Ξ_{X − 1}` is the trivial character `1 ∘ det` on rank `1` and zero in other ranks. {lean New.labelChar_X_sub_C}
- Green's τ: for `P` monic irreducible, `Ξ_P = τ_P`; if also `P(0) ≠ 0`, `τ_P` is `(−1)^δ` times the rank-`δ` part of Green's cuspidal function `greenCuspidal 𝔽 θ_α`, where `δ = deg P` and `θ_α` is formed with `Q = |𝔽|^δ`, for any root `α` of `P` in `K`. {lean New.labelChar_eq_greenTau} {lean New.greenTau_eq}
- A character for `P`: for `P` irreducible, a label of degree `δ`, with a root `α` in `K`, and a finite field `L ⊇ 𝔽` of degree `δ` (such as `𝔽(α)`), some character `J` of `GL_δ(𝔽′) ⋊ Gal(𝔽′/𝔽)` descends to `greenCuspidal 𝔽 θ_α` times `μ` over `𝔽` and to `(−1)^δ Ξ_P μ`, with `Ξ_P` formed over `𝔽′`. {lean New.exists_isChar_descendsTo_labelChar}
- The case `P(1) ≠ 0`: let `P` be a label of degree `δ ≥ 1` with `P(1) ≠ 0` and `Ξ_P = (−1)^δ` times the rank-`δ` part of `greenCuspidal 𝔽 θ` for a character `θ` of `K`, and let a character `J` of `GL_δ(𝔽′) ⋊ Gal(𝔽′/𝔽)` descend to `greenCuspidal 𝔽 θ` times `μ` over `𝔽` and to `(−1)^δ Ξ_P μ` over `𝔽′`. Then `Ξ_P` over `𝔽` lifts by characters to `Ξ_P` over `𝔽′`. {lean New.lift_labelChar_of_not_isRoot_one}

## Proof
1. Work classically. {lean lines 719-719}
2. By induction on labels and products, it suffices to lift `Ξ_P` for each monic irreducible `P` with `P(0) ≠ 0` and a root `α`; `Ξ_1 = 1` lifts. If `P(1) = 0`, then `P = X − 1`, and `Ξ_P` is the rank-one part of `1 ∘ det`, which lifts by determinants and rank parts. {lean lines 720-731}
3. Otherwise, with `δ = deg P ≥ 1`, Green's τ writes `Ξ_P` as `(−1)^δ` times the rank-`δ` part of `greenCuspidal 𝔽 θ_α`, a character for `P` gives `J`, and the case `P(1) ≠ 0` gives the lift. {lean lines 732-742}

## About this proof
This is Shintani lifting for Green's characters of `GL_ϱ` over a finite field: the character `Ξ_c` attached to a label `c` over `𝔽` lifts by characters to the character `Ξ_c` attached to the same polynomial over `𝔽′`. Since lifting is multiplicative under parabolic induction and labels factor into irreducible ones, only an irreducible `P` matters. `P = X − 1` gives the trivial character of `GL_1`; for any other `P`, with a root `α`, `Ξ_P` is up to sign a rank part of Green's cuspidal function for `θ_α`, and its lift comes from a character of the semidirect product built from the torus of `𝔽(α)`.

## Not opened
- The proofs of the cited lemmas: induction on labels, products, rank parts, determinants, rank one, Green's τ, a character for `P` and the case `P(1) ≠ 0`.
- The definitions of descent, rank parts, the parabolic-induction product, `τ_P`, Green's cuspidal function, `θ_α`, `μ` and the names of characters, beyond the words above.
- Three small facts used in step 2: `Ξ_1 = 1` lifts (by `simp`); the name of a trivial character is `1` (by `simp`); and a monic irreducible `P` with `P(1) = 0` is `X − 1` (Mathlib).
