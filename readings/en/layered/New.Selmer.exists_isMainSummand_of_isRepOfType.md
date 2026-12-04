## What this proof uses
- Standing assumptions: admissible data `D` with CM field `E`; a descent pair `O` over `E`: spaces of dimensions `#r < #n`, a character `μ` of `U(1)` of weight `O.weight`, and chosen places; `t′ = #n − #r`; a prime `ℓ` with `ι : ℂ ≅ ℚ̄_ℓ`; complex numbers `b(v, ·)` at the finite places `v`. {lean New.Selmer.exists_isMainSummand_of_isRepOfType} {lean New.DescentPair.rankDiff}
- Lift setting: among other conditions, `#r` and `t′` are odd, `#r ≤ r_D`, `t′ ≤ t_D`, and each `c_i` is a label of degree `#r` over the residue field of the chosen place `i`. {lean New.Selmer.IsLiftSetting}
- Type and level: `R` is continuous with non-degenerate trace form, and conjugating it by complex conjugation gives `R^∨(1 − #r)` on traces; at every place, near `1` inertia acts trivially (potentially crystalline above `ℓ`), the jumps are `J`, and away from `p₀ p₁` `R` is unramified (crystalline above `ℓ`). {lean New.Selmer.IsRepOfType} {lean New.Selmer.IsConjSelfDualOfLevel} {lean New.Selmer.IsConjSelfDual}
- Labels: at each place over the chosen place `i`, every inertia element of tame exponent `q` at level `(#r)!` is killed, in the Weil–Deligne sense, by `∏ (X − ι(χ(ξ)^q))` over the roots `ξ` of `c_i` with multiplicity, `χ` the faithful character of the residue field. {lean New.Selmer.IsRepOfType} {lean New.GaloisRep.IsLabelledAt}
- Weight conditions: the rank is between `1` and `r_D`, `t′ ≤ t_D`; for one `j ≤ m`, each jump is low or within `t_D` of `−ε w_j(σ)`; few jumps are small; at most `#r` jumps at `σ` and `σ̄` together are negative. {lean New.Selmer.IsMainSummandWeights}
- Like a main summand (7.2.119): with `#r − t′ = 2a`, under the lift-setting, type and weight conditions above, `R` twisted by `θ`, the avatar of the algebraic Hecke character `μ⁻¹(z / z̄) |z|^a`, is like a main summand with the lowered jumps and string length `t′`. {lean New.Selmer.IsRepOfType.isMainSummandLike_twistByChar} {lean New.Selmer.IsMainSummandLike}
- Main summand for `O` and `b`: `T` is like a main summand, and for every tame `ϑ`, descent pair `V` of character `μ ϑ`, eigenform `y` on `V` with Hecke polynomials `H` lifting `b`, and `S` attached to `H`, the trace of `S` times the normalising character is `θ₀ tr T + Σ_{e < t′} cyc^(−e)`, with `θ₀` the avatar of `ϑ⁻¹(z / z̄)`. {lean New.Selmer.IsMainSummand} {lean New.Selmer.HasLiftTrace} {lean New.Selmer.normalizingAvatar}
- Traces at Frobenius (7.2.121): for `V`, `y`, `H` as above and most Frobenius elements `s`, at places `v`, minus the normalising character at `s` times `ι` of the `X^(#n−1)` coefficient of `H(v)` is `θ₀(s) θ(s) ι(b(v, 1)) + Σ_{e < t′} cyc(s)^(−e)`. {lean New.Selmer.eventually_trace_frob_eq_of_hasLiftHeckePolynomial}
- Limits: a continuous function's values at Frobenius elements tend to its value at `g` along most Frobenius elements tending to `g`; for `S` attached to `H`, along the same filter, `ι` of each coefficient of `H(v)` tends to that of the characteristic polynomial of `S(g)`. {lean New.tendsto_mostFrobeniiAt} {lean New.GaloisRep.Attached.tendsto_charpoly_coeff}

## Proof
1. As `#r` and `t′` are odd, `#r − t′ = 2a`, and by 7.2.119 `T = θ R` is like a main summand. Fix `ϑ`, `V`, `y`, `H`, `S` and `g`. {lean lines 401-408}
2. Let `θ₀` be the avatar of `ϑ⁻¹(z / z̄)`; it is the inverse avatar of `ϑ`. {lean lines 409-410}
3. Along most Frobenius elements tending to `g`, the left side of 7.2.121 tends to minus the normalising character at `g` times the `X^(#n−1)` coefficient of the characteristic polynomial of `S(g)`, and the right side to `θ₀(g) θ(g) tr R(g) + Σ_{e < t′} cyc(g)^(−e)`. {lean lines 411-426}
4. The two sides agree eventually, so the limits agree. {lean lines 427-431}
5. The trace of `S(g)` is minus that coefficient, so the normalised trace of `S` is `θ₀ tr T + Σ_{e < t′} cyc^(−e)`, as required. {lean lines 432-435}

## About this proof
This is the step that turns a Galois representation built from Hecke eigenvalues into a main summand. Twisting `R` by `θ` lowers its jumps; the hypothesis is that the lowered jumps meet the weight conditions, and 7.2.119 gives the local and image conditions. The trace identity holds at Frobenius elements by 7.2.121, comparing Hecke polynomials of the lift and of `b`; both sides converge along most Frobenius elements tending to `g`, so the identity passes to every `g` in the limit.

## Not opened
- The proofs of 7.2.119 and 7.2.121, and of the two limit lemmas.
- The definitions of descent pairs, lift settings, labels, jumps, avatars, the normalising character and attached representations, beyond the words above.
