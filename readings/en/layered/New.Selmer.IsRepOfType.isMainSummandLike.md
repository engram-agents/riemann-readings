## What this proof uses
- Standing assumptions: admissible data `D` with CM field `E` and level primes `p₀`, `p₁`; a descent pair `O` over `E` with chosen places `w_i` and character `ψ`; a twist `ϑ` with tame part `ψ_ϑ`; labels `c`; a prime `ℓ`; an `ℓ`-adic representation `R` of `E` of rank `s`; a natural `q` and jumps `J`. {lean New.Selmer.IsRepOfType.isMainSummandLike} {lean New.Data.Twist}
- Lift setting (7.2.39): among other conditions, `ψ = ω^j ψ_ϑ` for some `1 ≤ j ≤ m`, `s ≤ r_D`, and over each `p_l` some chosen `w_i` above `p_l` has `c_i` primitive with `s = r_D`, or `c_i = X − 1` with `s = 1`. {lean New.Selmer.IsLiftSetting}
- Residue characters: `ω_w` is a character of the residue field at `w`, trivial unless `w` is chosen; at the chosen places it has order `q₂`. {lean New.Data.chiMLocal}
- Scaled labels (7.2.38): `c′_i` is `c_i` with its roots multiplied by the element of the residue field `𝔽_i` at `w_i` that names `ψ(w_i)⁻¹`. {lean New.Selmer.scaledTypePoly}
- Type (7.2.43): `R` is of type `(q, J, c′, ∅)` if it is conjugate self-dual of twist `1 − q`, has jumps `J` and empty level, and inertia at each `w_i` acts through the roots of `c′_i`; then `R` has finite type at every place off `ℓ`. {lean New.Selmer.IsRepOfType}
- Weight conditions (7.5.3) for a rank `s`, a string length `q` and jumps `J`: `1 ≤ s ≤ r_D` and `q ≤ 5 r_D`; for one `j′ ≤ m`, each jump lies in a fixed band away from `0` or within `5 r_D` of `∓` a lift weight; few jumps are small; at most `s` jumps at `σ` and `σ̄` together are negative. {lean New.Selmer.IsMainSummandWeights}
- Like a main summand (7.2.31), for `R` of rank `s`, jumps `J`, string length `q`: conjugate self-dual of twist `1 − q`, empty level, the weight conditions, and the four conditions (a)-(d) of the next line. {lean New.Selmer.IsMainSummandLike}
- Its conditions: (a) above `p₀ p₁` and off `ℓ`, a power prime to the place kills inertia and two determinants have bounded valuation; over all large coefficient rings a lattice's image (b) spans all matrices and (c) holds a scalar of cyclotomic character `p₀^s` or `p₁^s`; (d) see step 7. {lean New.Selmer.IsMainSummandLike}
- Common root power (7.2.78, 7.2.81): under the lift setting, with `c_i` primitive and `s = r_D` or `c_i = X − 1` and `s = 1`, the roots `ξ` of `c′_i` have a common power `y = ξ^e`; `y^x = 1` forces `q₂ ∣ j x`; `ξ^(#𝔽_i^s) = ξ`; and for each `u` the `(ξ^(#𝔽_i^a))^(ℓ^u)`, `a < s`, are distinct. {lean New.Selmer.IsCommonRootPower} {lean New.Selmer.IsLiftSetting.exists_isCommonRootPower}
- Inertia eigenvalues (7.2.82): for `R` of that type and a place `A` over `w_i` off `ℓ`, some `𝔰` in inertia and an injective multiplicative `τ` from the algebraic closure of `𝔽_i` into `ℚ̄_ℓ` make `R(𝔰)` killed by every polynomial vanishing at the `τ` of the roots of `c′_i`, with some `τ(ξ)`, a root of unity, an eigenvalue. {lean New.Selmer.IsRepOfType.exists_inertia_isRoot_charpoly}
- Ramification above `p₀ p₁` (7.2.77): for `R` of that type, condition (a) holds at every place `A` over `v ∣ p₀ p₁` off `ℓ`. {lean New.Selmer.IsRepOfType.exists_map_pow_eq_one_and_ellVal_det_le}
- Tame pairs (7.2.83): if `A` lies over `w ∣ p_l` off `ℓ`, `R` has finite type at `A` and is trivial on `N`-th powers of inertia for `N` a unit at `A`, and `𝔰` in inertia has `R(𝔰^(#𝔽^s)) = R(𝔰)` and an eigenvalue `ζ`, a root of unity, with `‖ζ^(#𝔽^a) − ζ^(#𝔽^b)‖ = 1` for `a ≠ b < s`, then (b) and (c) hold. {lean New.Selmer.eventually_span_eq_top_and_exists_scalar_of_tame_pair}
- Norms of differences (7.2.70): for a root of unity `ζ` in `ℚ̄_ℓ`, if `(ζ^a)^(ℓ^u) ≠ (ζ^b)^(ℓ^u)` for every `u`, then `‖ζ^a − ζ^b‖ = 1`. {lean New.Selmer.norm_pow_sub_pow_eq_one}
- Orders (7.2.72): for `1 ≤ j ≤ m`, `1 ≤ t ≤ 4 r_D + 2` and any `h`, `q₂` does not divide `j ℓ^h t`. {lean New.Selmer.not_q₂_dvd_mul_pow_mul}

## Proof
1. One of `p₀`, `p₁`, say `p_l`, is not `ℓ`, so the chosen `w = w_i` above `p_l` that the lift setting gives, with `c_i` primitive or `X − 1` and `ψ = ω^j ψ_ϑ`, is not above `ℓ`. The common root power gives `e` and `y`. {lean lines 555-567}
2. Take a place `A` over `w`. The inertia eigenvalues give `𝔰`, `τ` and an eigenvalue `τ(ξ)` of `R(𝔰)`, and `R` has finite type at `A`. {lean lines 568-570}
3. As `X^(#𝔽_i^s) − X` vanishes at every root of `c′_i`, `R(𝔰^(#𝔽_i^s)) = R(𝔰)`. As `τ` is injective, the `τ(ξ)^(#𝔽_i^a)`, `a < s`, stay distinct after raising to any `ℓ`-power, so their differences have norm `1`. {lean lines 571-579}
4. Ramification above `p₀ p₁` gives `N`, a unit at `A`, with `R` trivial on `N`-th powers of inertia; the tame pair then gives (b) and (c). {lean lines 580-582}
5. As `X^e − τ(y)` vanishes at every root of `c′_i`, `R(𝔰^e)` is the scalar `τ(y)`. {lean lines 583-587}
6. For any `h`, `u` and `1 ≤ t ≤ 4s + 2 ≤ 4 r_D + 2`, no `y^(ℓ^(h+u) t)` is `1`, as `q₂` does not divide `j ℓ^(h+u) t`; with `τ(y) = τ(ξ)^e` this gives `‖τ(y)^(ℓ^h t) − 1‖ = 1`. {lean lines 588-598}
7. So `𝔰^e`, in inertia above `p₀ p₁` off `ℓ`, acts by a scalar `τ(y)` with every `τ(y)^(ℓ^h t) − 1` a unit, for `1 ≤ t ≤ 4s + 2`: that is (d). With the self-duality, the weight conditions, and (a) at every place, `R` is like a main summand. {lean lines 599-608}

## About this proof
This lemma (7.2.84) turns a representation of a type, with the scaled labels and empty level, into one like a main summand when its jumps meet the weight conditions. The self-duality and the weights carry over, and ramification above `p₀ p₁` gives (a). The rest comes from inertia at one chosen place above a level prime other than `ℓ`, where the label is primitive or `X − 1`: there an inertia element acts with eigenvalues from the roots, whose Frobenius conjugates stay apart, which gives (b) and (c), and a power of it acts by the scalar `τ(y)`, of an order that `ℓ`-powers cannot reach. Its user, `isMainSummandLike_twistByChar` (7.2.119), applies it after a twist.

## Not opened
- The proofs of the common root power (7.2.81), of the inertia eigenvalues (7.2.82), of ramification above `p₀ p₁` (7.2.77) and of tame pairs (7.2.83).
- The definitions of the lift setting, the type, the weight conditions and the conditions of a main summand, beyond the words above.
