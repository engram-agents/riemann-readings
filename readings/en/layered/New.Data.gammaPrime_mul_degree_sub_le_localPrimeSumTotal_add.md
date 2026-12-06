## What this proof uses
- Standing assumptions: data `D` over parameters with the prime `d ≡ 7 mod 8`, `f` infinite places `τ`, weights `κ(τ)`, and the numbers `k`, `b`, `a`, `x`, `x₁`, `log b` of the data; a prime `p ≤ k`. {lean New.Data.gammaPrime_mul_degree_sub_le_localPrimeSumTotal_add}
- Near weights: a degree `l`, with total `|l| = Σ_τ l_τ`, is near the weights if `κ(τ) ≤ l_τ ≤ κ(τ) + x^42` at every place `τ`. {lean New.Data.IsNearWeights}
- The hypotheses: `l` is near the weights, and `ε`, `ι` assign natural numbers to the places such that every near pair `(τ, s′)` has `s′ = ε(τ)` and `ι(τ) = ⌊l_τ / p^{s′}⌋`. {lean New.Data.gammaPrime_mul_degree_sub_le_localPrimeSumTotal_add}
- Near pairs: `(τ, s)` is a near pair if `s ∈ I_p`, `s < l₀/2`, and `τ` and its partner `−p^s τ` are `b`-places; `I_p` is the odd numbers if `p` is inert in `ℚ(√−d)`, all `s ≥ 1` if `p = d`, and empty if `p` splits; `l₀` is the least power of `3` above `27` times the tower exponent. {lean New.Data.IsNearPair}
- The numbers `γ_p` and `v(π_p)`: `γ_p = gammaPrime d p` and `v(π_p)` (`1/2` if `p = d`, else `1`) are at most `1`. {lean New.gammaPrime} {lean New.gammaPrime_le_one} {lean New.piPrimeValuation_le_one}
- The predicted valuation and its identity: `S_p` is the sum over `τ` of `v(π_p) Σ_{s ∈ I_p} (κ(τ)/p^s − κ(−p^s τ))₊`; with `R_τ` the sum of `min(κ(τ)/p^s, κ(−p^s τ))` over `s ∈ I_p`, which is at least `0`, `γ_p Σ_τ κ(τ) − S_p = v(π_p) Σ_τ R_τ`. {lean New.Data.localPrimeSumTotal} {lean New.Data.partnerMinSum} {lean New.Data.partnerMinSum_nonneg} {lean New.Data.mul_sum_weight_sub_localPrimeSumTotal}
- The bound on `R_τ`: for `c ≥ 0` and a natural number `s₀`, if every near pair `(τ, s)` has `s = s₀` and `κ(τ)/p^s ≤ c + 1`, then `R_τ ≤ c + 1 + l₀ a/x₁ + 2b/(k p)`. {lean New.Data.partnerMinSum_le}
- The loss product: `B(y) = (y⁻ + 1) ⋯ (y⁻ + q)`, the product of the `q = ⌈6b/k⌉` integers after `y⁻ = (y − q)₊`; for every natural number `y`, `3(log b + 2) + x^42 + 1 + l₀ a/x₁ + 2b/(k p) ≤ v_p(B(y))`. {lean New.Data.lossProduct} {lean New.Data.lossFactorCount} {lean New.Data.error_le_padicValNat_lossProduct}

## Proof
1. Write `γ = γ_p`; `γ ≤ 1`. {lean lines 409-410}
2. As `l` is near the weights and `γ ≤ 1`, `γ |l| ≤ γ Σ_τ κ(τ) + f x^42`. {lean lines 411-415}
3. By the identity, `v(π_p) ≤ 1` and `R_τ ≥ 0`, `γ Σ_τ κ(τ) − S_p ≤ Σ_τ R_τ`. {lean lines 416-420}
4. At each place, every near pair `(τ, s′)` has `s′ = ε(τ)` and `κ(τ)/p^{s′} ≤ l_τ/p^{s′} < ι(τ) + 1`, so the bound on `R_τ` with `s₀ = ε(τ)` and `c = ι(τ)` and the loss product give `3(log b + 2) + x^42 + R_τ − ι(τ) ≤ v_p(B(l_τ))`. {lean lines 421-428}
5. Sum over `τ`, with `Σ_τ 3(log b + 2) = 3f(log b + 2)`, and combine with steps 2 and 3. {lean lines 429-435}

## About this proof
This compares `γ_p |l|`, for a degree `l` near the weights, with the predicted valuation `S_p`, up to the integers `ι(τ)` and the valuations `v_p(B(l_τ))`. The excess of `γ_p |l|` over `S_p` is at most `f x^42` from the degree plus `Σ_τ R_τ`. Each `R_τ` is controlled by its near pairs, if any: they all have exponent `ε(τ)`, and their term is at most `ι(τ) + 1`; and the errors at each place are absorbed by the valuation of the loss product `B(l_τ)`. So `γ_p |l| − Σ_τ ι(τ) + 3f(log b + 2)` is at most `S_p` plus the valuations `v_p(B(l_τ))`.

## Not opened
- The proofs of the identity, the bound on `R_τ`, the loss-product bound and the two bounds by `1`.
- The definitions of the data, the weights, the `b`-places, the partner `−p^s τ`, the tower exponent, `l₀`, `I_p` and `v(π_p)` beyond the words above.
