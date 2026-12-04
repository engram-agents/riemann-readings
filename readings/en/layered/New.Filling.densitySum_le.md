## What this proof uses
- Standing assumptions: admissible filling data `S` over a CM field `E`, with principal level `M`; a finite set `T` of finite places; a finite set `A` of units of `E`; a natural number `n`, the length of the sieve system (any length, not the shape's `n` of 4.6.112). An element of `E` is integral off `T` if it is integral at every finite place outside `T`. {lean New.Filling.densitySum_le} {lean New.Filling.ratIntegralOff}
- Global sieve systems (4.6.74, 4.6.76): heads have, in each position, a unit at every infinite place and a unit of the product of the completions at `T`. A global sieve system of length `n` has forms `J_i`, `i ≤ n + 1`, on pairs of heads, weights `Λ_i`, decay `Δ` and mass bound `B₀`; one of its axioms is `|J_0| ≤ B₀` at every pair of heads. {lean New.Filling.GlobalHead} {lean New.Filling.IsGlobalSieveSystem} {lean New.SieveSystem}
- Decay bounds (4.6.77): `BoundsDecay Δ ε` says that for every entry `j` and every `c` with `‖c_v‖⁻¹ ≤ |m_v|/M` at each infinite place `v`, the sum of `Δ` over any finite set of nonzero frequencies integral off `T`, at the scales `c_v / frameScaleSq(v, j)`, is at most `ε`; here `m_v = realM v`. {lean New.Filling.BoundsDecay} {lean New.Filling.realM} {lean New.Filling.frameScaleSq}
- Heads and constants (4.6.79, 4.6.80): for `p : Fin i → A` and a unit `τ`, `scaledHead(p, τ)` is the head with entries `p`, then `τ`, then `1`, scaled at the infinite places and read at `T`; `poissonConst_j` is the constant of Poisson summation in the entry `j`. {lean New.Filling.scaledHead} {lean New.Filling.poissonConst}
- Density sums (4.6.83): `densitySum_0` is the real part of `J_0` at the empty head `scaledHead(∅, 1)` paired with itself, and `densitySum_{i+1} = Σ_{τ ∈ A}` of the real part of `entryDensity_i` at the scaled entry of `τ`. {lean New.Filling.densitySum} {lean New.Filling.entryDensity}
- The weight hypothesis: a real `Γ` with `(Σ_{p : Fin i → A} Λ_i(scaledHead(p, 1)))² ≤ Γ ∏_{j<i} poissonConst_j` for every `i ≤ n`.
- Nonnegative constants (4.6.81): `poissonConst_j ≥ 0` for every `j`. {lean New.Filling.poissonConst_nonneg}
- One step (4.6.91): if `S` is admissible, `τ` and `1/τ` are integral off `T` for `τ ∈ A`, `1/M` is integral off `T`, `J` is a global sieve system of length `n` with mass bound `B₀`, weights `Λ ≥ 0` and decay `Δ` with `BoundsDecay Δ ε` and `ε ≥ 0`, then for `i ≤ n`, `densitySum_{i+1} ≤ poissonConst_i · (densitySum_i + 2ε (Σ_{p : Fin i → A} Λ_i(scaledHead(p, 1)))²)`. {lean New.Filling.densitySum_succ_le_mul_densitySum_add}

## Proof
1. Induct on `i`. {lean lines 755-755}
2. For `i = 0`: `densitySum_0` is the real part of `J_0` at a pair of heads, so it is at most `|J_0|`, which is at most `B₀` by the axiom; the empty product is `1`, so this is the claim. {lean lines 756-756}
3. From `i` to `i + 1 ≤ n + 1`: then `i ≤ n`, and `poissonConst_i ≥ 0` (4.6.81). {lean lines 757-759}
4. The one step (4.6.91) gives `densitySum_{i+1} ≤ poissonConst_i · (densitySum_i + 2ε σ_i²)`, `σ_i = Σ_{p : Fin i → A} Λ_i(scaledHead(p, 1))`. With `ε ≥ 0`, putting in the bound for `i` and the weight hypothesis gives `(∏_{j≤i} poissonConst_j) · (B₀ + 2(i + 1)Γε)`. {lean lines 760-762}

## About this proof
The lemma adds up the one-step bound (4.6.91) along the entries. Each step bounds the next density sum by the constant of Poisson summation in the next entry times the sum of the previous density sum and an error of `2ε` times the squared sum of the weights; the hypothesis on `Γ` makes that error at most `2Γε` times the product of the constants so far. Starting from the mass bound `B₀` at `i = 0`, after `i` steps the density sum is at most `(∏_{j<i} poissonConst_j) · (B₀ + 2iΓε)`. Its user is the global sieve, 4.6.112 (`sieve`).

## Not opened
- The proof of the one step (4.6.91).
- The definitions of admissible filling data, of `entryDensity` and of the scaled entries, beyond the words above.
