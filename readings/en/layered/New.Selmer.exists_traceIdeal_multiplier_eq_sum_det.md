## What this proof uses
- Standing assumptions: a group `G`, a commutative ring `O` and an `O`-algebra `L`; representations `u_z` of `G` by matrices over `O`, for `z` in a set `𝒴`; variables `X_j`, `j ∈ J`, with `J` finite; an algebra `S` of families `𝒴 → L[X_j]` and an `S`-module `𝒥` of such families; `𝓧 ⊆ 𝒴`. {lean New.Selmer.exists_traceIdeal_multiplier_eq_sum_det}
- The blocks: on `𝓧`, `u_z` is, after reindexing, a block `ρ_z` plus finitely many characters `ξ_ν` with `ξ_0 = 1`. {lean New.Selmer.exists_traceIdeal_multiplier_eq_sum_det}
- Actions: `O[X_j][G]` acts through a representation by extending it (`polyAction`) and through a character likewise (`polyChar`); a block decomposition of `u_z` carries over to these extensions. {lean New.Selmer.polyAction} {lean New.Selmer.polyChar} {lean New.Selmer.polyAction_eq_reindex}
- Coordinates: elements `g_i ∈ G`, `i ∈ ι` with `ι` finite, and `ζ_g(i) ∈ O` with `u_z(g) − 1 = Σ_i ζ_g(i) (u_z(g_i) − 1)` for all `g` and `z`. {lean New.Selmer.AreCoordinates}
- Trace ideals: `S` holds the `X_j` and the coefficients of the characteristic polynomials of the `u_z(g)` as constant families; `𝒥` holds `p tr u_z(g)` and the traces of the ties (next line) times `g` under `u_z`, for `p ∈ O`, elements `τ_l`, `φ_l` of `G` and polynomials `ε_j` over `O`. {lean New.Selmer.IsTraceIdeal}
- Tied rows: a row `(a_i)` over `O[X_j][G]` is tied if `Σ_i a_i (g_i − 1)` lies in the left ideal spanned by what every `u_z` kills, by `p I`, by the ties `τ_l − 1 − X_j ε_j(φ_l) (φ_l − 1)` for `l = (j, ±)`, and by `I ρ₀`, with `I` the augmentation ideal. {lean New.Selmer.tiedRows} {lean New.Selmer.tieIdeal} {lean New.Selmer.rowValue}
- The normaliser: for `γ`, `γ′` in `G` and `c₁ ∈ O`, `ρ₀ = ν₁ + (1 − ν₁)(γ′ − 1)` with `ν₁ = c₁ (γ − 1)`; it is `0` on `ξ_0 = 1`. {lean New.Selmer.tiedNormaliser}
- Separating data: `λ` and `θ` in `O[X_j][G]` with `λ` equal to `1` on every character and `0` on every block `ρ_z`, `z ∈ 𝓧`, and `θ` equal to `μ₀ ∈ O[X_j]` on `ξ_0` and `0` on the other characters. {lean New.Selmer.exists_traceIdeal_multiplier_eq_sum_det}
- The factorisation through `S`: as `S` holds the `X_j`, the map from `O[X_j]` to the constant families factors through `S`. {lean New.Selmer.exists_ringHom_comp_eq_algebraMap}
- Tied rows split (`exists_mulVec_eq_add_mul_of_mem_tiedRows`): for a matrix `A` of tied rows, each row value `Σ_i a_i (g_i − 1)` of `A` is `ϖ + ϰ ρ₀`, with the traces of all `ϖ g` in `𝒥` and `ϰ` in the left ideal of the `g_i − 1`. {lean New.Selmer.exists_mulVec_eq_add_mul_of_mem_tiedRows}
- Ribet's element for tied rows (`exists_ribet_element_of_tied_rows`): for such a split square matrix `A` with `ρ₀` `0` on `ξ_0`, and `ρ₁` that is `μ₀` on `ξ_0` and `0` on the other summands, some `𝔣 ∈ S` multiplies `det u_z(w)` into `𝒥` for every `w` in the left ideal of the `g_i − 1`, and on `𝓧` it is `μ₀ det(A through ρ_z) ∏_ν det(A through ξ_ν)`. {lean New.Selmer.exists_ribet_element_of_tied_rows}
- Determinants as rows (`det_polyAction_rowValue`): `det Σ_g ω_g (u_z(g) − 1)` is the determinant of `w = Σ_i (Σ_g ω_g ζ_g(i)) (g_i − 1)` acting through `u_z`. {lean New.Selmer.det_polyAction_rowValue} {lean New.Selmer.coordRows}
- The conclusion (7.3.108): for square matrices `B₀` and `H_α` (`α` in a finite set) of tied rows and weights `𝔴_α ∈ O[X_j]`, one `𝔣 ∈ S` multiplies the determinants of all combinations `Σ_g ω_g (u_z(g) − 1)` into `𝒥`, and on `𝓧` it is `Σ_α 𝔴_α μ₀ det(B₀ through ρ_z) ∏_ν det(H_α through ξ_ν)`. {lean New.Selmer.exists_traceIdeal_multiplier_eq_sum_det}

## Proof
1. Write the actions of `O[X_j][G]` through `u_z`, `ρ_z` and `ξ_ν`, and lift `O[X_j]` to `S`. {lean lines 239-250}
2. `S` holds the coefficients of the characteristic polynomials of these actions; `ρ₀` is `0` on `ξ_0`; and `ρ₁ = λθ` is `0` on each block, `μ₀` on `ξ_0` and `0` on the other characters. {lean lines 251-258}
3. For each `α`, the rows of `A_α = (1 − λ) B₀ + λ H_α` are tied, so they split, and Ribet's element for tied rows gives `𝔣_α ∈ S`. {lean lines 259-271}
4. Put `𝔣 = Σ_α 𝔴_α 𝔣_α`, with `𝔴_α` lifted to `S`. {lean lines 272-272}
5. The determinant of a combination is that of `w` through `u_z`, with `w` in the left ideal of the `g_i − 1`; each `𝔣_α` multiplies it into `𝒥`, hence so does `𝔣`. {lean lines 273-281}
6. On `𝓧`, `A_α` is `B₀` through `ρ_z`, where `λ` is `0`, and `H_α` through each `ξ_ν`, where `λ` is `1`; so `𝔣_α` takes the claimed value there. {lean lines 282-291}

## About this proof
This is the gluing in Ribet's lemma to first order: tied rows for the block (`B₀`) and for the characters (`H_α`) are combined into one matrix per `α` by the projector `λ`, which is `1` on the characters and `0` on the block. Ribet's element for each combined matrix brings every determinant `det Σ_g ω_g (u_z(g) − 1)` into `𝒥`, since by the coordinates that determinant is the determinant of an element of the left ideal of the `g_i − 1`. On `𝓧` each element is `μ₀` times the block's determinant times the product of the characters' determinants, and the weights `𝔴_α` sum them. Its user is Ribet's lemma to first order (7.3.117, `exists_isCommonRibetElement_addVal_le`), where `μ₀` is the separating constant on `ξ_0`.

## Not opened
- The proofs of Ribet's element for tied rows, the splitting of tied rows, the factorisation through `S`, determinants as rows, and the block decomposition of the extended actions.
- The definitions of the extended actions, tied rows and the tie ideal, trace ideals and the normaliser, beyond the words above.
