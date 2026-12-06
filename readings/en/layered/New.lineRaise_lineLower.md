## What this proof uses
- Standing assumptions: a number field `E`; a finite place `w` of `E` whose residue field `𝔽_w` has `q` elements; a finite index set of size `n` with an index `i`; a complex representation `ρ` of `GL_n(E_w)` on a complex vector space `W`; a vector `y` in `W` fixed by `J_line`. {lean New.lineRaise_lineLower} {lean New.FinPlace.q} {lean New.levelSpace}
- The line stabiliser: `J_line` is the stabiliser in `GL_n(𝒪_w)` of the line of the basis vector `e_i` modulo `w`. {lean New.lineStabilizer}
- The operators: `T⁺` and `T⁻` are the sums of `ρ` over chosen representatives of the cosets in `J_line ϖ_i J_line / J_line` and in `J_line ϖ_i⁻¹ J_line / J_line`, where `ϖ_i = diag(ϖ, 1, …, 1)` has the chosen uniformiser `ϖ` of `w` at the index `i`. {lean New.lineRaise} {lean New.lineLower} {lean New.lineElement}
- The mean: `e_sph` is the action of the mean of chosen lifts to `GL_n(𝒪_w)` of all elements of `GL_n(𝔽_w)`. {lean New.sphericalMean}
- Translates: for nonzero `ζ ∈ 𝔽_wⁿ`, `y[ζ]` is the translate of `y` by a chosen element of `GL_n(𝒪_w)` that takes `e_i` to `ζ` modulo `w`. {lean New.lineTranslate}
- `T⁻` maps vectors fixed by `J_line` to vectors fixed by `J_line`. {lean New.lineLower_mem}
- `T⁺` as a sum: for a vector `v` fixed by `J_line`, `T⁺ v` is the sum, over the linear forms `λ` on `𝔽_wⁿ` with `λ(e_i) = 1`, of the translates of `v` by chosen representatives `r_λ` of the cosets of `T⁺`. {lean New.lineRaise_eq_sum} {lean New.raiseCosetRep}
- One coset on `T⁻ y`: for a form `λ` with `λ(e_i) = 1`, `r_λ` takes `T⁻ y` to the sum of the `y[ζ]` over the `ζ` with `λ(ζ) = 1`. {lean New.raiseCosetRep_apply_lineLower}
- The line of `e_i`: `y[ζ] = y` for every nonzero `ζ` on the line of `e_i`. {lean New.lineTranslate_eq_self}
- Counting: over a field with `q` elements in dimension `n`, if `h(ζ) = y` for the nonzero multiples `ζ` of `e_i`, then the sum of `h(ζ)` over the forms `λ` with `λ(e_i) = 1` and the `ζ` with `λ(ζ) = 1` is `q^(n−2) (y + ∑_{ζ ≠ 0} h(ζ))`, with an integer exponent. {lean New.sum_sum_dotProduct_eq_one_eq_smul}
- The residue field of `w` has `q` elements. {lean New.card_ResField}
- All translates: the sum of the `y[ζ]` over all `ζ ≠ 0` is `(qⁿ − 1) e_sph y`. {lean New.sum_lineTranslate}

## Proof
1. The residue field is finite, so the sums below are finite. {lean lines 703-705}
2. `T⁻ y` is fixed by `J_line`, so by `T⁺` as a sum and one coset, `T⁺ T⁻ y` is the sum over the forms `λ` with `λ(e_i) = 1` of the sums of the `y[ζ]` over the `ζ` with `λ(ζ) = 1`. {lean lines 706-710}
3. As `y[ζ] = y` on the line of `e_i` and `𝔽_w` has `q` elements, counting turns this into `q^(n−2) (y + ∑_{ζ ≠ 0} y[ζ])`. {lean lines 711-714}
4. By all translates, the inner sum is `(qⁿ − 1) e_sph y`. {lean lines 715-715}

## About this proof
For a vector fixed by the stabiliser of a line modulo `w`, the composite of the two line operators is `q^(n−2) (1 + (qⁿ − 1) e_sph)`. After `T⁻`, the coset of `T⁺` for a form `λ` with `λ(e_i) = 1` lands on the vectors `ζ` with `λ(ζ) = 1`. The vector `e_i` is reached from every such form, its other multiples from none, and each vector off the line of `e_i` from `q^(n−2)` of them. The sum of the translates over all `ζ ≠ 0` equals its image under `e_sph`, being fixed by `GL_n(𝒪_w)`, and each translate has the mean `e_sph y`. The exponent `n − 2` is an integer, so for `n = 1` it is `q⁻¹`. Its user is the line relation at a split place (`lineRelation_offAction`), which uses it on a level of a unitary representation.

## Not opened
- The proofs of `T⁺` as a sum, one coset, the line of `e_i`, counting and all translates.
- The choices of representatives, lifts and translates, beyond the words above.
