## What this proof uses
- Standing assumptions: a field `k` of characteristic `0`, a number `n`, and a point `z` of projective space `ℙ^n` over `k` with coordinates in `k`. {lean New.Variety.projSpace.exists_map_pointClass_eq_nsmul_map_cup} {lean New.Variety.projSpace}
- Point classes: `[P]` is the class of a `k`-point `P` of a functor with an atlas of dimension `h` in the Hodge cohomology of degree `h` of the free abelian group on its points; `∧` is the product of Hodge classes through the exterior algebra. {lean New.Variety.pointClass} {lean New.Variety.cup} {lean New.Variety.exteriorAlg}
- Charts: `ℙ^n` has an atlas of dimension `n`, so it is separated and chart-covered in dimension `n`; the product `ℙ^n × ℙ¹` is then separated (by an unnamed instance for products of separated functors) and chart-covered in dimension `n + 1`. {lean New.Variety.projSpace.hasAtlas} {lean New.Variety.HasAtlas.isChartCovered} {lean New.Variety.IsChartCovered.prod}
- The line product: `L : ℙ^n × ℙ¹ → ℙ^(n+1)` sends `([v], [w₀ : w₁])` to the point with coordinate `w₀ Σ_i v_i` in place `0` and `(w₁ − i w₀) v_i` in place `i + 1`, for `i = 0, …, n`. {lean New.Variety.projSpace.lineProductMap}
- Coordinate points: `e_j` is the point of `ℙ^n` with coordinate `1` in place `j` and `0` elsewhere, so `e_0 = [1 : 0 : … : 0]`; in `ℙ¹`, `[1 : j]` is the point with coordinates `1` and `j`. {lean New.Variety.projSpace.affinePoint}
- Points of projective space (`mk_eq_mk_iff_cross_mul`): for unimodular vectors `v` and `w`, `[v] = [w]` exactly when `v_i w_j = w_i v_j` for all indices `i` and `j` (the 2×2 minors vanish). {lean New.Variety.projSpace.mk_eq_mk_iff_cross_mul}
- The fibre equations (`exists_eq_map_affinePoint_of_mul_eq_zero`): for unimodular `v` and `u` over a local `k`-algebra with `(u₁ − i u₀) v_i = 0` for all `i`, some `j` has `[v] = e_j` and `[u] = [1 : j]`, these points carried from `k`. {lean New.Variety.projSpace.exists_eq_map_affinePoint_of_mul_eq_zero} {lean New.Variety.structureMap}
- Images of points: for a `k`-point `P` and a map of `k`-algebras from `A` to `B`, the map carries the image of `P` in `A` to the image of `P` in `B`. {lean New.Variety.map_map_structureMap}
- Coincidence sets: for maps `c` and `u` from `W`, a finite set `s` of `k`-points of `W` is their coincidence set when they agree on `s`, every coincidence with values in the dual numbers `k[ε]` (`ε² = 0`) is constant (the image of its base point under `k → k[ε]`), and every coincidence with values in a field comes from a point of `s`. {lean New.Variety.IsCoincidenceSet} {lean New.Variety.constMap}
- The fixed point formula (`map_pointClass_eq_sum_of_isCoincidenceSet`): let `X` have an atlas of dimension `h`, `P` a `k`-point of `X`, and `f : W → X` with `W` separated and chart-covered in dimension `h`. If `s` is the coincidence set of the constant map at `P` and `f`, then `f` pulls `[P]` back to `Σ_(w ∈ s) [w]`. {lean New.Variety.map_pointClass_eq_sum_of_isCoincidenceSet}
- Product classes (`cup_pointClass`): for `X`, `Y` with atlases of dimensions `h` and `1` and a `k`-point `y = (y₁, y₂)` of `X × Y`, the image of `[y₁] ∧ [y₂]` in the Hodge cohomology of `ℤ[X × Y]` is `[y]`. {lean New.Variety.IsPointSum.cup_pointClass} {lean New.Variety.freeAb.prod}
- All points alike (`pointClass_eq_pointClass_affinePoint`): every `k`-point of `ℙ^n` has the class of `[1 : 0 : … : 0]`. {lean New.Variety.projSpace.pointClass_eq_pointClass_affinePoint}

## Proof
1. Let `W = ℙ^n × ℙ¹` and `y_j = (e_j, [1 : j])` for `j = 0, …, n`. {lean lines 839-841}
2. The points `y_j` form the coincidence set of the constant map at `[1 : 0 : … : 0]` and `L`. {lean lines 842-857}
   1. Over a local `k`-algebra, if `L(v, u) = [1 : 0 : … : 0]`, the minors in place `i + 1` and `0` give `(u₁ − i u₀) v_i = 0` for all `i`, so by the fibre equations `(v, u)` is the image of some `y_j`. {lean lines 843-849}
   2. So a coincidence with values in `k[ε]`, a local ring, is the image of some `y_j`, which is constant; each `y_j` is a coincidence, by the minors; and a coincidence with values in a field is the image of some `y_j`. {lean lines 850-857}
3. Let `m` be the number of distinct points `y_j`; `m ≠ 0`, as `y_0` is one of them. {lean lines 858-858}
4. By the fixed point formula, whose hypotheses on `W` and `ℙ^(n+1)` hold by the charts, `L` pulls `[1 : 0 : … : 0]` back to the sum of the classes `[y]` of these `m` points. {lean lines 859-860}
5. Each `[y]` is the image of `[y₁] ∧ [y₂]` by product classes, and `[y₁] = [z]` and `[y₂] = [1 : 0]` as all points of `ℙ^n` and of `ℙ¹` have one class; so the sum is `m` times the image of `[z] ∧ [1 : 0]`. {lean lines 861-864}

## About this proof
This lemma computes the pull-back of the class of `[1 : 0 : … : 0]` along the line product `L`. The fibre of `L` over `[1 : 0 : … : 0]` is the points `(e_j, [1 : j])`, `j = 0, …, n`, and it is reduced: over any local `k`-algebra the equations force one of them, so a coincidence with values in `k[ε]` has no tangent part. The fixed point formula then gives the pull-back as the sum of the classes of these points. Each is the product of the classes of its two components, and in projective space all `k`-points have one class, so every term is the image of `[z] ∧ [1 : 0]`. The multiple is the number of points. Its user, `hodgeTateMap_pointClass_ne_zero`, needs only that `m ≠ 0`.

## Not opened
- The proofs of the fibre equations, the fixed point formula, product classes, all points alike and the charts.
- The definitions of Hodge cohomology, point classes, the exterior-algebra product, charts and atlases, and separated functors, beyond the words above.
