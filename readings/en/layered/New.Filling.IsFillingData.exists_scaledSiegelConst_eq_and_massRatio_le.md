## What this proof uses
- Standing assumptions: a filling `S` of shape `𝔰` over a CM field `E`, with `ϱ` hyperbolic planes; `M` its level; `T` a conjugation-stable finite set of finite places with an integral place structure on its completions, and `1/M` integral off `T`. {lean New.Filling.IsFillingData.exists_scaledSiegelConst_eq_and_massRatio_le} {lean New.Shape} {lean New.Filling.ideleM} {lean New.Floors.IntegralPlace} {lean New.integralOff}
- Filling data: `G` is a filling datum at `T`, a large lattice datum on the middle lattice whose modulus is the component of `M` at `T` and whose character is that of `S`. {lean New.Filling.IsFillingData} {lean New.Floors.IntegralPlace.IsLargeLatticeData} {lean New.Filling.latticeMiddle}
- Groups and measures: `K(M)` is the principal congruence subgroup of `G`, the integral isometries congruent to `1` modulo `M`; `Z` is a group between `K(M)` and the integral isometries, with cosets `Z/K(M)`; `μ` is the measure that `G` gives the unitary group at `T`. {lean New.Floors.PlaceData.congruenceSubgroup} {lean New.Floors.PlaceData.IntermediateGroup} {lean New.Floors.PlaceData.IntermediateGroup.Cosets} {lean New.Floors.PlaceData.groupMeasure}
- The measure of `H`: `H` fixes all basis vectors outside the definite part `X₀`; `μ_H`, a measure given by `G`, is carried by `H` and invariant under right translation by `H`. {lean New.Floors.PlaceData} {lean New.Shape.Form.besselH}
- Lattice data: for `G`, the box is the group of integral isometries at `T` and has `μ_H`-measure `1`. {lean New.Floors.IntegralPlace.IsLatticeData}
- Masses: `fl` is the product of the floor volumes of `G` below `ϱ`; the normalized mass of `Z` is `μ(Z) μ(K(M)) / fl²`. {lean New.Floors.PlaceData.unipotentMass} {lean New.Floors.PlaceData.IntermediateGroup.massRatio}
- Constants: for a subgroup `A`, `Ā` is the image modulo `M` of its integral points; `𝖴` is the Bessel unipotent group and `R` the Bessel subgroup; `|Ū|` is the order of the unipotent reduction; and the scaled Siegel constant is `|R̄| |Ū|` times the number of classes times the Siegel constant `c_S`. {lean New.Filling.reducedImage} {lean New.Shape.Form.besselU} {lean New.Shape.Form.besselS} {lean New.Filling.unipotentOrder} {lean New.Filling.scaledSiegelConst} {lean New.Filling.Classes} {lean New.Filling.siegelConst}
- Lifting to adeles (`exists_isIntegralOff_toPlaces_eq`): every unitary element at `T` is the projection of a finite adelic element integral off `T`, which lies in `H` if the element does. {lean New.Filling.exists_isIntegralOff_toPlaces_eq}
- Index (`card_reducedImage_mul_measure_congruenceSubgroup_eq`): for a filling datum and a subgroup `B` of the finite adelic unitary group, if an s-finite `ν` is carried by projections of elements of `B` integral off `T` and invariant under right translation by the projections of all elements of `B`, then `|B̄| ν(K(M))` is the `ν`-measure of the integral points. {lean New.Filling.IsFillingData.card_reducedImage_mul_measure_congruenceSubgroup_eq}
- Cosets (`exists_forall_mul_inv_mem_congruenceSubgroup_iff_eq`): for `y ∈ Z` exactly one coset `w` has `y w⁻¹ ∈ K(M)` for its chosen representative. {lean New.Floors.PlaceData.IntermediateGroup.exists_forall_mul_inv_mem_congruenceSubgroup_iff_eq}
- Unipotent mass (`unipotentOrder_mul_unipotentMass_eq_one`): for a filling datum, `|Ū| fl = 1`. {lean New.Filling.IsFillingData.unipotentOrder_mul_unipotentMass_eq_one}
- Bessel orders (`card_reducedImage_besselS`): `|R̄| = |H̄| |Ū|`. {lean New.Filling.card_reducedImage_besselS}
- Right invariance (`isMulRightInvariant_groupMeasure`): `μ` is invariant under right translation. {lean New.Floors.PlaceData.isMulRightInvariant_groupMeasure}
- The conclusion: some real `C > 0` has: the scaled Siegel constant is `C` times the number of classes times `c_S`; and the normalized mass of `Z` is at most `μ_H(K(M)) μ(K(M))² |Z/K(M)| C`. {lean New.Filling.IsFillingData.exists_scaledSiegelConst_eq_and_massRatio_le}

## Proof
1. Take `C = |R̄| |Ū|`: the first property is the definition of the scaled Siegel constant, `C > 0` as `M ≥ 2` and `R̄` is a finite group, and it remains to bound `μ(Z) μ(K(M))` by the bound times `fl²`. {lean lines 263-266}
2. `μ_H` is carried by `H` and invariant under `H`; the box is the group of integral isometries, of `μ_H`-measure `1`. {lean lines 269-273}
3. By lifting to adeles, `μ_H`-almost every point is the projection of an element of `H` integral off `T`. {lean lines 274-277}
4. So index, for `B = H` and `ν = μ_H`, gives `|H̄| μ_H(K(M)) = 1`. {lean lines 278-281}
5. By cosets, `Z` is covered by the translates of `K(M)` by the coset representatives, each of measure `μ(K(M))` as `μ` is right invariant (right invariance), so `μ(Z) ≤ |Z/K(M)| μ(K(M))`. {lean lines 282-288}
6. Then `μ(Z) μ(K(M)) ≤ |Z/K(M)| μ(K(M))²`, which by step 4 and unipotent mass is `|H̄| μ_H(K(M)) μ(K(M))² |Z/K(M)| (|Ū| fl)²`. {lean lines 289-297}
7. By Bessel orders `|H̄| |Ū|² = |R̄| |Ū| = C`, so this is `μ_H(K(M)) μ(K(M))² |Z/K(M)| C fl²`. {lean lines 298-304}

## About this proof
The squared class sums of the filling theorem are bounded by Siegel's formula with a scaled constant, divided by the normalized mass of `Z`. This lemma ties the two together: one real `C > 0` both scales the Siegel constant and bounds the normalized mass. Here `C = |R̄| |Ū|`, the order of the reduction of the Bessel subgroup times that of the unipotent group. The bound covers `Z` by cosets of `K(M)` and computes `μ_H(K(M))` as `1/|H̄|` from the box. With `|Ū| fl = 1`, the floor volumes cancel. Its user is the bound on squared class sums (`sum_mul_norm_sum_cosetAmplitude_sq_le_lastEntryDensity`).

## Not opened
- The proofs of lifting to adeles, index, cosets, unipotent mass and Bessel orders.
- The definitions of place data, the floor measures, the box, reductions and the Siegel constant, beyond the words above.
