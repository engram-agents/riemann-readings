## What this proof uses
- Standing assumptions: data `D` with `m = D.m` lifts; the target forms are the good forms on the hermitian space `Y₀ = D.spaceY 0`. {lean New.Data.exists_adjoint_chain_comp_eq_smul_rallisProduct} {lean New.Data.targetForms} {lean New.Data.spaceY}
- The chain map (5.4.165): for an `m`-fold twist `ϑ`, `u = Θ ϑ` is the chain `ι_ϑ` of lifts from forms of principal level on `Y₀` to forms on `Y_m` (3.2.544), restricted to the target forms, and `u*` is the adjoint of `u` for the inner products of forms. The chain `ι_ϑ` is injective (5.4.160). {lean New.Data.Θ} {lean New.Data.lowerChainAtLevel} {lean New.Data.lowerChainAtLevel_injective}
- The scalar: for an integer `g`, `s(ϑ) = N(ϑ)^(g/2) ∏_{1 ≤ i < j ≤ m} R_{ij}(ϑ)`, with `N(ϑ) = ϑ.normQ` the norm of the modulus of `ϑ` and `R_{ij}(ϑ) = D.quotientRatio i j ϑ` a product of `t = D.t` ratios of Hecke values of the quotient of the `j`-th and `i`-th untwisted lift characters at `ϑ^(j−i)`. The product of the `R_{ij}(ϑ)` is at least `0` (5.4.175). {lean New.Data.TameChar.normQ} {lean New.Data.quotientRatio} {lean New.Data.prod_quotientRatio_nonneg}
- Rallis series: `τ_1(ϑ) = (D.descentPair ϑ 1).twistFactor` is the twist factor of the first lift, and `T(ϑ)` (5.4.169) is the product, in the order `j = 1, …, m`, of the series `T_j(ϑ^j)` of Rallis' formula for the `j`-th lift at `ϑ^j`, an operator on the target forms. {lean New.Data.rallisProduct} {lean New.Data.descentPair} {lean New.DescentPair.twistFactor}
- Absolute value up to a norm power (5.4.60): for a real function `h` on the `m`-fold twists, a function `c` on them has absolute value `h` up to a norm power if `|c(ϑ)|² = C′ N(ϑ)^q h(ϑ)²` for every `ϑ`, with a real `C′`, possibly `0`, and an integer `q` that do not depend on `ϑ`. {lean New.Data.HasAbsUpToNormPower}
- Gram form of the chain (5.4.171): some complex numbers `c(ϑ)`, with absolute value `∏_{1 ≤ i < j ≤ m} R_{ij}` up to a norm power, have `⟨u v, u v′⟩ = c(ϑ) τ_1(ϑ)^m ⟨v, T(ϑ) v′⟩` for every `m`-fold twist `ϑ` and all target forms `v` and `v′`. {lean New.Data.exists_inner_chain_eq}
- Dividing by the trivial twist (5.4.176): if `c` has absolute value `∏_{1 ≤ i < j ≤ m} R_{ij}` up to a norm power and `c(1) ≠ 0`, some integer `g` has `|c(ϑ) / c(1)| = s(ϑ)` for every `m`-fold twist `ϑ`. {lean New.Data.HasAbsUpToNormPower.exists_norm_div_eq_mul_prod_quotientRatio}

## Proof
1. Take the numbers `c(ϑ)` of the Gram form of the chain. {lean lines 310-313}
2. Suppose `c(1) = 0`. For a target form `v` and `u = Θ 1`, the Gram form at the trivial twist gives `⟨u v, u v⟩ = 0`, so `u v = 0` and, as `u` is the injective chain `ι_1` restricted to the target forms, `v = 0`: the target forms are zero. {lean lines 314-321}
3. So `u* u` and `T(ϑ)` are both `0` for every `ϑ`, and `C₀ = 1`, `g = 0` and the numbers `s(ϑ)` in place of `c(ϑ)` serve, since `|s(ϑ)| = s(ϑ)` as `s(ϑ) ≥ 0`. {lean lines 322-328}
4. Suppose `c(1) ≠ 0`. Dividing by the trivial twist gives `g` with `|c(ϑ) / c(1)| = s(ϑ)`, so `|c(ϑ)| = C₀ s(ϑ)` for `C₀ = |c(1)| > 0`. {lean lines 329-336}
5. For target forms `v` and `v′`, `⟨v, u* u v′⟩ = ⟨u v, u v′⟩ = c(ϑ) τ_1(ϑ)^m ⟨v, T(ϑ) v′⟩` by the Gram form. As this holds for every `v`, `u* u = c(ϑ) τ_1(ϑ)^m T(ϑ)`. {lean lines 337-342}

## About this proof
This is the norm of the chain: on the target forms, `u* u` for the chain of `m` lifts is the scalar `c(ϑ) τ_1(ϑ)^m` times the product `T(ϑ)` of the Rallis series of the `m` lifts, where `|c(ϑ)|` is a fixed constant `C₀` times `s(ϑ)`. The content is in the Gram form of the chain (5.4.171). This proof turns its identity of inner products into an identity of operators and fixes the constant `C₀` by the value of `c` at the trivial twist. The case `c(1) = 0` is handled separately: there the target forms are zero and every operator on them is `0`. Its user is 5.4.178 (`exists_chainDeterminant_eq_pow_mul_prod_liftDeterminant`), which takes determinants.

## Not opened
- The proofs of the Gram form of the chain (5.4.171), of 5.4.176 and of the injectivity of the chain (5.4.160).
- The definitions of the data, the target forms, the lifts and the chain, the Rallis series and the twist factor, the twists and their moduli, and the ratios of Hecke values, beyond the words above.
