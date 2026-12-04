## What this proof uses
- Standing assumptions: admissible filling data `S` over a CM field `E` with Weil data, with principal level `M`; a finite set `T` of finite places, stable under conjugation; a finite set `A` of units of `E`; a natural number `n`, the length of the sieve system. {lean New.Filling.densitySum_succ_le} {lean New.Filling.M} {lean New.Filling.ratIntegralOff}
- Global sieve systems (4.6.74, 4.6.76): heads have, in each position, a unit at every infinite place and a unit of the product of the completions at `T`. A global sieve system of length `n` has forms `J_i`, `i ≤ n + 1`, on pairs of heads, weights `Λ_i`, decay `Δ` and mass bound `B₀`. {lean New.Filling.GlobalHead} {lean New.Filling.IsGlobalSieveSystem} {lean New.SieveSystem}
- Decay bounds (4.6.77): `BoundsDecay Δ ε` says that for every entry `j` and every `c` with `‖c_v‖⁻¹ ≤ |m_v|/M` at each infinite place `v`, the sum of `Δ` over any finite set of nonzero frequencies integral off `T`, at the scales `c_v / frameScaleSq(v, j)`, is at most `ε`; here `m_v = realM v`. {lean New.Filling.BoundsDecay} {lean New.Filling.realM} {lean New.Filling.frameScaleSq}
- Heads and constants (4.6.79, 4.6.80): for `p : Fin i → A` and a unit `τ`, `scaledHead(p, τ)` is the head with entries `p`, then `τ`, then `1`, scaled at the infinite places and read at `T`; `poissonConst_i = vol(Ô)/∏_v frameScaleSq(v, i)²`. {lean New.Filling.scaledHead} {lean New.Filling.poissonConst}
- Entry densities (4.6.82, 4.6.83): `entryDensity_i` at a point is the sum of `J_{i+1}` over the pairs of heads with first `i` entries in `A` and that point as common entry `i`; `densitySum_{i+1}` is the sum over `τ ∈ A` of its real part at the scaled entry of `τ`. {lean New.Filling.entryDensity} {lean New.Filling.densitySum}
- The density (4.6.86, 4.6.87): for `i ≤ n`, `entryDensity_i` is a nonnegative real number at each point, and lower semicontinuous at the scaled entries. {lean New.Filling.entryDensity_nonneg} {lean New.Filling.lowerSemicontinuousAt_entryDensity}
- Summing one entry (4.6.13, 4.6.14): for `i ≤ n` and finitely many heads, the sum of `J_{i+1}` over all pairs with a common entry `i` is integrable in that entry, and its integral is the sum of `J_i` over the pairs. {lean New.SieveSystem.integrable_sum_update} {lean New.SieveSystem.integral_sum_update}
- The twisted integral (4.6.15): twisted by the global character `ψ` at `ξ` times the entry, for a unit `ξ`, that integral has modulus at most `Δ(ξ)` times the squared sum of the weights `Λ_i` of the heads. {lean New.SieveSystem.norm_integral_mul_sum_update_le} {lean New.Filling.globalChar}
- Scales (4.4.28, 4.4.77): `frameScaleSq(v, j) > 0`, and `|m_v| = M ‖Φ_v ϖ‖/(2π)`, with `ϖ` the generator of the different and `Φ_v` the chosen complex embedding at `v`. {lean New.Filling.frameScaleSq_pos} {lean New.Filling.abs_realM_eq}
- Poisson summation (4.6.73): take units integral off `T`, as points scaled at infinity by `u_v > 0`, and `f ≥ 0` integrable, lower semicontinuous at them, with `|f̂(ξ)| ≤ Δ(ξ) s` at units `ξ`, `s ≥ 0`. If `Δ` sums to at most `ε` over nonzero frequencies integral off `T` at the scales `2πi/(Φ_v ϖ u_v)`, then `Σ f` over the points is at most `vol(Ô)/∏_v u_v² · (ε s + ∫ f)`. {lean New.Filling.sum_ratPoint_le_mul_add_integral_of_fourier_le}

## Proof
1. Let the density be `entryDensity_i`. For `i ≤ n` it is a nonnegative real number (4.6.86) and integrable (4.6.13). {lean lines 626-628}
2. Its real part integrates to the real part of `Σ_{p, q} J_i(scaledHead(p, 1), scaledHead(q, 1))` (4.6.14). {lean lines 629-631}
3. At each unit `ξ`, the density being real, its transform has modulus at most `Δ(ξ) σ_i²` with `σ_i = Σ_p Λ_i(scaledHead(p, 1))` (4.6.15). {lean lines 632-637}
4. At each infinite place `‖2πi/(Φ_v ϖ)‖⁻¹ ≤ |m_v|/M` (4.4.77), so the decay bound at the entry `i` bounds the sums of `Δ` by `ε` at the scales `2πi/(Φ_v ϖ)` over `frameScaleSq(v, i)`. {lean lines 638-639}
5. Poisson summation (4.6.73) over `A` at the scales `frameScaleSq(v, i) > 0`, with lower semicontinuity (4.6.87), bounds `densitySum_{i+1}` by `poissonConst_i (ε σ_i² + Re Σ_{p, q} J_i)`. {lean lines 640-644}

## About this proof
This is Poisson summation in the entry `i` of the global sieve. The density sum of length `i + 1` is a sum of a nonnegative density over the points of `A`; up to `poissonConst_i`, the frequency `0` gives its integral, which is the sum of `J_i` over all pairs of heads of length `i`, and the nonzero frequencies give at most `ε` times the squared sum of the weights, by the decay bound at the scales of the frame. Its user is 4.6.91 (`densitySum_succ_le_mul_densitySum_add`), one step of the sieve.

## Not opened
- The proofs of Poisson summation (4.6.73), of 4.6.13 to 4.6.15 and of 4.6.86 and 4.6.87.
- The definitions of admissible filling data, of the global character and of the scaled entries, beyond the words above.
