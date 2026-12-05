## What this proof uses
- Standing assumptions: data `D` with `m = D.m` lifts, a flag `z` that picks one of two triangles of spaces, and a row `i < m`. {lean New.Data.exists_hasSum_inner_triangleFirstLift}
- Nodes and lifts: `F_{i,n}` is the space of forms at the node `(i, n)`; for an `m`-fold twist `ϑ` (a twist whose tame part, raised to any power `j` with `1 ≤ j ≤ m`, is non-trivial at every place of its finite set `Q` of places), `λ : F_{i,n} → F_{i,n+1}` is the theta lift for `ϑ` that adds one block. {lean New.Data.TriangleForm} {lean New.Data.triangleLift} {lean New.Data.MFoldTwist}
- Copies of the base: `σ_i : F_{0,0} → F_{i,0}` is the isometry made of `i` passages to the opposite space, and `V` is the space of forms at `(0, 0)` fixed by the base level. The first lift of row `i` is `u ↦ λ(σ_i u)`, from `F_{0,0}` to `F_{i,1}`. {lean New.Data.triangleNegEquiv} {lean New.Data.triangleBase} {lean New.Data.triangleFirstLift}
- Weights: `w_0(ϑ) = triangleGLCard z ϑ 0`, the order of the general linear group of the node `(0, 0)` modulo the modulus `𝔪` of the triangle for `ϑ`. {lean New.Data.triangleGLCard} {lean New.Data.triangleModulus}
- Cosets and terms: `γ` runs over the cosets of the finite adelic group at `(0, 0)` mod its points integral off the places of `𝔪` and their conjugates; for `u, y₀ ∈ F_{0,0}`, `t_γ(u, y₀)` is `⟪u, g y₀⟫` times the vacuum coefficient at the chosen representative `g` of `γ`, over the number of matrices modulo `𝔪` with rows indexed by node `(0, 1)`, columns by `(0, 0)`. {lean New.Data.TriangleCoset} {lean New.Data.triangleRallisTerm}
- Adjoint forms lie in `V` (5.4.116): for `i < m`, `y₀ ∈ V` and `v₀ ∈ F_{0,0}` with `⟪v₀, u⟫ = ⟪λ(σ_i y₀), λ(σ_i u)⟫` for all `u ∈ F_{0,0}`, `v₀` lies in `V`. {lean New.Data.mem_triangleBase_of_inner_eq_inner_triangleFirstLift}
- The first lift is injective on `V` (5.4.117): for `i < m` and `y₀ ∈ V`, `λ(σ_i y₀) = 0` gives `y₀ = 0`. {lean New.Data.eq_zero_of_triangleFirstLift_eq_zero}
- The inner product formula (5.4.118): for `i < m` there is a constant `C` such that for every `ϑ`, `y₀ ∈ V` and `u ∈ F_{0,0}` the series `Σ_γ C t_γ(u, y₀)` has sum `w_0(ϑ) ⟪λ(σ_i u), λ(σ_i y₀)⟫`. {lean New.Data.exists_hasSum_triangleRallisTerm}

## Proof
1. Take the constant `C` of the inner product formula (5.4.118). {lean lines 507-507}
2. For each `ϑ` and `y₀ ∈ V`, the series statement is 5.4.118 for that `C`; it remains to show that a `v₀` with `⟪v₀, u⟫ = ⟪λ(σ_i y₀), λ(σ_i u)⟫` for all `u` lies in `V`, and that `v₀ = 0` gives `y₀ = 0`. {lean lines 508-508}
3. `v₀` lies in `V` by 5.4.116. {lean lines 509-509}
4. If `v₀ = 0`, then with `u = y₀`, `⟪λ(σ_i y₀), λ(σ_i y₀)⟫ = ⟪0, y₀⟫ = 0`, so `λ(σ_i y₀) = 0`, and 5.4.117 gives `y₀ = 0`. {lean lines 510-512}

## About this proof
This theorem (5.4.119) collects what the triangle needs from the first lift of each row: one constant `C`, the same for every twist, gives the inner product of two first lifts as a series over cosets (5.4.118), and the form at the corner that represents `u ↦ ⟪λ(σ_i y₀), λ(σ_i u)⟫` stays in `V` and vanishes only with `y₀`. The first is a restatement; the second combines 5.4.116 with the injectivity 5.4.117, as a zero form makes the lift of `y₀` have norm zero. Its users are 5.4.154 (`exists_isTriangle`) and 5.4.170 (`exists_inner_weightedChain_eq`).

## Not opened
- The proofs of 5.4.116, 5.4.117 and 5.4.118: the last two rest on Rallis' inner product formula for the first edge of each row, and 5.4.116 on how translations pass through the lift.
- The definitions of the theta lift, the vacuum coefficient and the base level, beyond the words above.
