## What this proof uses
- Standing assumptions: admissible filling data `S` over a CM field `E`, with principal level `M`; a finite set `T` of finite places; a finite set `A` of units of `E`; a natural number `n`, the length of the sieve system (any length, not the shape's `n` of 4.6.112). An element of `E` is integral off `T` if it is integral at every finite place outside `T`. {lean New.Filling.densitySum_succ_le_mul_densitySum_add} {lean New.Filling.ratIntegralOff}
- Global sieve systems (4.6.74, 4.6.76): heads have, in each position, a unit at every infinite place and a unit of the product of the completions at `T`. A global sieve system of length `n` has forms `J_i`, `i ≤ n + 1`, on pairs of heads, weights `Λ_i`, decay `Δ` and mass bound `B₀`. {lean New.Filling.GlobalHead} {lean New.Filling.IsGlobalSieveSystem} {lean New.SieveSystem}
- Decay bounds (4.6.77): `BoundsDecay Δ ε` says that for every entry `j` and every `c` with `‖c_v‖⁻¹ ≤ |m_v|/M` at each infinite place `v`, the sum of `Δ` over any finite set of nonzero frequencies integral off `T`, at the scales `c_v / frameScaleSq(v, j)`, is at most `ε`; here `m_v = realM v`. {lean New.Filling.BoundsDecay} {lean New.Filling.realM} {lean New.Filling.frameScaleSq}
- Heads and constants (4.6.79, 4.6.80): for `p : Fin i → A` and a unit `τ`, `scaledHead(p, τ)` is the head with entries `p`, then `τ`, then `1`, scaled at the infinite places and read at `T`; `poissonConst_j` is the constant of Poisson summation in the entry `j`. {lean New.Filling.scaledHead} {lean New.Filling.poissonConst}
- Density sums (4.6.83): `densitySum_0` is the real part of `J_0` at the empty head `scaledHead(∅, 1)` paired with itself, and `densitySum_{i+1} = Σ_{τ ∈ A}` of the real part of `entryDensity_i` at the scaled entry of `τ`. {lean New.Filling.densitySum} {lean New.Filling.entryDensity}
- Nonnegative constants (4.6.81): `poissonConst_j ≥ 0` for every `j`. {lean New.Filling.poissonConst_nonneg}
- Poisson summation (4.6.88): if `τ` is integral off `T` for `τ ∈ A` and `J` is a global sieve system of length `n` with `BoundsDecay Δ ε`, then for `i ≤ n`, `densitySum_{i+1} ≤ poissonConst_i · (ε σ_i² + Re Σ_{p, q} J_i(scaledHead(p, 1), scaledHead(q, 1)))`, with `p`, `q` over `Fin i → A` and `σ_i = Σ_p Λ_i(scaledHead(p, 1))`. {lean New.Filling.densitySum_succ_le}
- The pairs of heads (4.6.90): if also `1/τ` for `τ ∈ A` and `1/M` are integral off `T`, `ε ≥ 0` and `Λ ≥ 0`, then for `i ≤ n`, `Re Σ_{p, q} J_i(scaledHead(p, 1), scaledHead(q, 1)) ≤ densitySum_i + ε σ_i²`: the pairs with a common last entry give `densitySum_i`, the others the error. {lean New.Filling.re_sum_sum_le_densitySum_add}

## Proof
1. `poissonConst_i ≥ 0` (4.6.81). {lean lines 738-738}
2. Poisson summation (4.6.88) bounds `densitySum_{i+1}` by `poissonConst_i` times `ε σ_i²` plus the real part `R` of `Σ J_i` over all pairs of heads. As `poissonConst_i ≥ 0`, the bound `R ≤ densitySum_i + ε σ_i²` (4.6.90) goes inside the product, and the errors add to `2ε σ_i²`. {lean lines 739-741}

## About this proof
This is the one step of the global sieve. Poisson summation in the entry `i` turns the density sum of length `i + 1` into, up to the constant `poissonConst_i`, the term at the frequency `0` plus an error from the nonzero frequencies. The term at `0` is the sum of `J_i` over all pairs of heads of length `i`: the pairs with a common last entry make up `densitySum_i`, and the other pairs give a second error. By the decay bound, each error is at most `ε` times the squared sum of the weights. Its user is 4.6.92 (`densitySum_le`), which adds these steps up along the entries.

## Not opened
- The proofs of Poisson summation (4.6.88) and of the bound on the pairs (4.6.90).
- The definitions of admissible filling data, of `entryDensity` and of the scaled entries, beyond the words above.
