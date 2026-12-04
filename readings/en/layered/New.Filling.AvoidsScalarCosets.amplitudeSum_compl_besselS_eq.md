## What this proof uses
- Standing assumptions: a CM field `E` with a primitive root of unity of order 5040; admissible filling data `S` of shape `𝔰` over `E` (4.4.64); classes `c`, `c′`; a set `Ω` of reductions avoiding the scalar cosets, and a reduction `s ∈ Ω`; a side, full or cut. {lean New.Filling.AvoidsScalarCosets.amplitudeSum_compl_besselS_eq} {lean New.Filling.IsAdmissible}
- Blocks (4.4.76, 4.4.44): for a set `T` of rational elements, the block `A_T(c, s, c′)` is the sum of the amplitudes (4.4.74) of the `γ ∈ T` over `(c, s, c′)`, those with `h_c⁻¹ γ h_c′` integral with reduction `s`, `h_c` the class representative. {lean New.Filling.amplitudeSum} {lean New.Filling.termsOver} {lean New.Filling.amplitude}
- Avoiding the scalar cosets (4.4.602, 4.4.409): `Ω` meets no coset `ζ R̄₀` of the reduction `R̄₀` of the Bessel subgroup `R₀`, for integral `ζ ≠ 1` in `E` with `ζ ζ̄ = 1`. {lean New.Filling.AvoidsScalarCosets} {lean New.Filling.InScalarCoset}
- Agreeing characters (4.4.163): `γ` agrees if the character `unipotentChar` (4.4.82) takes the same value at `u` and `u′` whenever `u γ = γ u′`, for rational `u`, `u′` in the Bessel unipotent group. {lean New.Filling.CharsAgree} {lean New.Filling.unipotentChar}
- The remaining terms (4.4.572): `Γ*` is the set of rational `γ` with `𝗀(γ) = termDisc γ ≠ 0` (4.4.24), or which agree, have `𝗀(γ) = 0` and move the span of the first `ϱ` frame vectors, which are isotropic. {lean New.Filling.remainingTerms} {lean New.Filling.termDisc}
- Norm-one pairs (4.4.154, 4.4.153): a norm-one pair occurs for `γ` from level `0` if, for one `ζ` with `ζ ζ̄ = 1`, at every index the flags of the frame and of its image under `γ` share a vector with leading coefficients `ζ` and `1`. {lean New.NormOnePairOccursFrom} {lean New.PairOccursAt}
- Stable sets (4.4.84): `T` is stable if `u⁻¹ γ u′ ∈ T` exactly when `γ ∈ T`, for rational `u`, `u′` in the Bessel unipotent group; the complement of `R₀` (4.4.599) and `Γ*` (4.4.574) are stable, and `u⁻¹ γ u′` agrees exactly when `γ` does (4.4.570). {lean New.Filling.IsStable} {lean New.Filling.isStable_compl_besselS} {lean New.Filling.isStable_remainingTerms} {lean New.Filling.charsAgree_mul_mul_iff_of_mem_besselU}
- Norm-one pairs and `Γ*`: every element of `R₀` has a norm-one pair from level `0` (4.4.604); no `γ` with one lies in `Γ*` (4.4.576); and an agreeing `γ` outside `Γ*` has one (4.4.577). {lean New.Filling.normOnePairOccursFrom_zero_of_mem_besselS} {lean New.NormOnePairOccursFrom.notMem_remainingTerms} {lean New.Filling.CharsAgree.normOnePairOccursFrom_zero}
- Off the scalar cosets (4.4.603): if `Ω` avoids the scalar cosets and `s ∈ Ω`, no `γ` off `R₀` over `(c, s, c′)` has a norm-one pair from level `0`. {lean New.Filling.AvoidsScalarCosets.not_normOnePairOccursFrom_zero}
- Disagreeing sets (4.4.425): if `T` is stable and no element of `T` agrees, every block of `T` is `0`. {lean New.Filling.amplitudeSum_eq_zero_of_not_charsAgree}
- Splitting a block (4.5.505): for sets `T`, `T′`, the block of `T` is that of `T ∖ T′` plus that of `T ∩ T′`. {lean New.Filling.amplitudeSum_eq_inter_compl_add_inter}

## Proof
1. Every element of `Γ*` lies off `R₀`: an element of `R₀` has a norm-one pair from level `0`, so it is not in `Γ*`. {lean lines 527-531}
2. The set of the `γ` off `R₀`, outside `Γ*`, that do not agree is stable, since the complement of `R₀` and `Γ*` are stable and agreeing is kept by `γ ↦ u⁻¹ γ u′`. {lean lines 532-536}
3. No element of that set agrees, so its block is `0`. {lean lines 537-538}
4. An agreeing `γ` off `R₀` and outside `Γ*` has a norm-one pair from level `0`, so it is not over `(c, s, c′)`, as `Ω` avoids the scalar cosets and `s ∈ Ω`; the block of these `γ` is an empty sum. {lean lines 539-544}
5. Split the block of the complement of `R₀` along `Γ*`, which it contains by step 1, and then the rest along agreeing: the two pieces of the rest are `0`. {lean lines 545-547}

## About this proof
This identifies, over a set `Ω` of reductions off the scalar cosets, the blocks of the terms off the Bessel subgroup with those of the remaining terms `Γ*`. A term off the subgroup and outside `Γ*` either has characters that disagree, and those cancel in each block, or agrees and so has a norm-one pair from level `0`; such a term is an integral `ζ` with `ζ ζ̄ = 1` times an element of the subgroup; over a reduction in `Ω`, `ζ ≠ 1` is excluded by `Ω`, and `ζ = 1` would put the term in the subgroup. Its user is the bound on the second moment off the Bessel subgroup (4.4.611), which replaces the terms off the subgroup by `Γ*` over each block at `s ∈ Ω`.

## Not opened
- The proofs of the stability, norm-one pair and scalar coset lemmas, of the cancellation of disagreeing sets and of splitting.
- The definitions of the amplitude, the Bessel subgroup and its unipotent group, the character, the frame and its flags, beyond the words above.
