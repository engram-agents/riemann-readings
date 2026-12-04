## What this proof uses
- Standing assumptions: a CM field `E` with a primitive 5040th root of unity and `f` infinite places; filling data `S` with prime `N = S.N` and `ϱ` hyperbolic planes; classes `c`, `c′`, a reduction `s` compatible with the unipotent character (`S.Agrees s`) and a term `γ` over `c`, `s`, `c′` of cell rank `j ≤ ϱ + 1`; a natural `h ≤ S.meetNorm s`. {lean New.Filling.minorNorm_sq_le_linkDiscSq_mul}
- Links and forms: `link γ` is a space of pairs of middle vectors; `Q = S.linkMetric` is a hermitian metric on such pairs, and the two `z`-forms are the `z`-rows of the middle Gram matrix in either copy. {lean New.Filling.linkMetric}
- Squared discriminants: for rational columns `u` and an invertible finite adelic matrix `b`, `D(u; b) = S.linkDiscSq u b = |Nm det(uᴴ Q u)| · [det b]²`, `Nm` the norm to `ℚ` and `[·]` the generalised index. {lean New.Filling.linkDiscSq} {lean New.genIndex}
- Integral lifts: adelic columns have integral lifts (`HasIntegralLifts`) if they are images under the link map of vectors of the lattice of `c` that are adelic combinations of rational vectors orthogonal to the frames `A` and `γ A`. {lean New.Filling.HasIntegralLifts}
- Sizes: `μ = S.minorNorm j γ`, the normalised norm of the leading minor of order `j` of the products of the frames; `G` is the larger of `S.termDiscNorm γ` and `N^f μ`. {lean New.Filling.minorNorm} {lean New.Filling.termDiscNorm}
- The two pairs (4.5.501, 4.5.502): two pairs `ε` (`linkVectorPairs γ`) have `εᴴ Q u` equal to the values of the two `z`-forms on columns `u` in `link γ`, and their Gram matrix `εᴴ Q ε` is that of `z⁺` and `Υ_γ⁻¹ z⁺` for the positive Gram matrix, reindexed by an injective map. {lean New.Filling.linkVectorPairs_mul_linkMetric_mul} {lean New.Filling.gram_linkVectorPairs} {lean New.Filling.zFormIndex_injective}
- Liouville (4.5.47, 4.5.58): `Q` is positive definite at every infinite place. For such a metric, columns `m`, `m′` with `det(mᴴ Q m′) ≠ 0` and invertible finite adelic `g`, `g′`: if `0 ≤ h` and `h ≤ [δ]` whenever `δ = det(gᴴ mᴴ Q m′ g′)` is a unit, then `h² ≤ [det g]² |Nm det(mᴴ Q m)| |Nm det(m′ᴴ Q m′)| [det g′]²`. {lean New.Filling.liouville_gram} {lean New.Filling.linkMetric_posDef}
- The index (4.5.530): for `S.Agrees s`, `γ` over `c`, `s`, `c′`, columns `ω` with integral lifts, and `ρ` choosing rows among the two `z`-forms, both of them unless `h = 1`: if the minor of their values on `ω` on the rows `ρ` is a unit of the finite adeles, its generalised index is at least `h`. {lean New.Filling.HasIntegralLifts.le_genIndex_det_zRowBlockDiagonal}
- The Gram minor (4.5.531): for cell rank `j`, `r ≤ 2` with `r ≤ 1` unless `j = ϱ + 1`, and `ρ` choosing `r` of `z⁺`, `Υ_γ⁻¹ z⁺` injectively, the principal minor on `ρ` of their Gram matrix has `|Nm| · μ² ≤ G²`. {lean New.Filling.HasCellRank.abs_norm_minor_gram_linkVectors_mul_le}
- Independent rows: a matrix with a left inverse is injective, and then some choice of rows has a nonzero minor. {lean New.HasLeftInv.injective_mulVec} {lean New.det_eval_eq_zero_iff_not_linearIndependent}

## Proof
1. Let `ε` be the two pairs; as the columns of `u` lie in `link γ`, `εᴴ Q u` is the matrix of values of the two `z`-forms on `u` (4.5.501). {lean lines 265-271}
2. The `z`-forms are injective on the span of `u`, so some `ρ`, choosing `r` of the two forms, has a nonzero minor on `u`; `ρ` is injective, since a repeated row would make the minor `0`. {lean lines 272-279}
3. Let `ε_ρ` be the `r` pairs of `ε` chosen by `ρ`. Then `ε_ρᴴ Q u` is the submatrix on `ρ` of the values on `u`, and `ε_ρᴴ Q u b` is the submatrix on `ρ` of the values of the `z`-forms on `ω`, by the hypothesis on `ω`. {lean lines 280-286}
4. The Gram matrix `ε_ρᴴ Q ε_ρ` is the principal minor on `ρ` of the Gram matrix of `z⁺` and `Υ_γ⁻¹ z⁺` (4.5.502). {lean lines 287-290}
5. If the minor on `ω` is a unit, its generalised index is at least `h` (4.5.530): `ρ` is a bijection unless `h = 1`, since `r = 2` when `h ≠ 1`. {lean lines 291-296}
6. Liouville with `m = ε_ρ`, `m′ = u`, `g = 1` and `g′ = b` gives `h² ≤ D(u; b) g_ρ`, where `g_ρ = |Nm det(ε_ρᴴ Q ε_ρ)|`. {lean lines 297-302}
7. By step 4 and the Gram minor (4.5.531), applied to `ρ` followed by the injective reindexing, `g_ρ μ² ≤ G²`. {lean lines 303-306}
8. As `D(u; b) ≥ 0`, `h² μ² ≤ D(u; b) g_ρ μ² ≤ D(u; b) G²`. {lean lines 307-310}

## About this proof
The `z`-forms see the columns `u` through two fixed pairs of the link: their values on `u` are products with these pairs for the metric `Q`. Choosing as many of the pairs as there are columns turns the values into one square matrix `ε_ρᴴ Q u`. Its determinant has index at least `h`, because `u b` takes the values of lattice vectors, so the Liouville inequality bounds `h²` by the discriminant `D(u; b)` times the Gram determinant of the chosen pairs. That Gram determinant is a minor of the Gram matrix of `z⁺` and `Υ_γ⁻¹ z⁺`, which the cell rank bounds by `(G/μ)²`. Its user, 4.5.541 (`nonempty_linkSplitting`), applies it to the columns that complete the intersection of two links.

## Not opened
- The proofs of 4.5.47, 4.5.58, 4.5.501, 4.5.502, 4.5.530 and 4.5.531.
- The definitions of links, the metric `Q`, the `z`-forms, the pairs `ε`, the generalised index, `S.Agrees`, `S.meetNorm`, the cell rank and the norms, beyond the words above.
