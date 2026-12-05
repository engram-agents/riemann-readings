## What this proof uses
- Standing assumptions: data `D`, a lift index `j` (1.3.253, `1 ≤ j ≤ m` for the number `m` of lifts), the forms on `V_j`, the target of the `j`-th lift at the trivial twist `1` (3.2.488), and an automorphism `σ` of `ℂ`. {lean New.Data.normSqAt_comparisonOp_le} {lean New.Data.LiftIndex} {lean New.Data.descentPair}
- Sizes: `‖φ‖_σ²` is the sum over the classes `g` of the squared Gram norms of the vectors `σ(φ(g))`, which is at least `0` (6.1.38); the squared Gram norm of a coordinate vector `ξ` is the real part of `ξ* G ξ` for the integer Gram matrix `G`. {lean New.LevelPlaces.LevelForm.normSqAt} {lean New.LevelPlaces.LevelForm.normSqAt_nonneg} {lean New.weylNormSq}
- Tuples (6.2.303, 6.2.305): a tuple `ζ` has one form on the definite space `V°` for each choice (6.2.100), given by its values at the classes of `U(V°)` at principal level `ϖ²`, with `ϖ` the integer of `E` whose prime divisors are the chosen places (6.2.82); `‖ζ‖_σ²` is the sum over these pairs of the squared Gram norms of the conjugated values. {lean New.Data.FormTuples} {lean New.Rows.formTupleNormSq} {lean New.Data.ChoiceIndex} {lean New.Data.SecondFactorClasses}
- The operator (6.1.42): `U_1 = n_Aut hk² glue glue*`, with `glue` the gluing map at the trivial twist from tuples to forms on `V_j` (6.2.333) and `glue*` its adjoint, `hk > 0` the hook number of the diagram `μ⁻` that gives the weight of the forms on `V°` (6.2.298), and `n_Aut` the chosen group order (3.2.300). {lean New.Data.comparisonOp} {lean New.Rows.glue} {lean New.Rows.hookNumberMinus} {lean New.hookNumber_pos} {lean New.Data.chosenGroupOrder}
- The gluing bound (6.2.352): `‖glue ζ‖_σ² ≤ exp(2A) ‖ζ‖_σ²` for every `σ`, where `A = f m b log² b`, `f` is the number of infinite places (1.3.66) and `b` the weight at the `b`-places (1.3.62). {lean New.Rows.normSqAt_glue_le} {lean New.Data.f} {lean New.Data.b}
- A tight frame (6.1.47, 6.1.49): tuples `e_u`, for `u` in a finite index set, with `Σ_u ⟨e_u, ζ⟩ e_u = hk² ζ` for every tuple `ζ` and squared norm at most `hk²` at every automorphism of `ℂ`. {lean New.Data.exists_tight_frame_formTuples} {lean New.Data.TightFrameIndex}
- Rank one (6.1.50): for such a frame, `U_1 φ = Σ_u n_Aut ⟨glue e_u, φ⟩ glue e_u`. {lean New.Data.comparisonOp_eq_sum}
- Cauchy–Schwarz for conjugates: `‖σ⟨φ′, φ⟩‖ ≤ ‖φ‖_σ ‖φ′‖_σ′` with `σ′ = conj ∘ σ ∘ conj`. {lean New.LevelPlaces.LevelForm.norm_map_inner_le}
- Gram norms: the square root of the squared Gram norm satisfies the triangle inequality, and `σ ∘ (z ξ)` has squared Gram norm `‖σ z‖²` times that of `σ ∘ ξ`. {lean New.sqrt_weylNormSq_sum_le} {lean New.weylNormSq_comp_smul} {lean New.weylNormSq_nonneg}
- Counting (6.1.52): the number of pairs of a choice and a class, times `(the frame size · n_Aut hk²)²`, is at most `exp(2A)`. {lean New.Data.card_prod_mul_card_tightFrameIndex_mul_sq_le}

## Proof
1. Put `A = f m b log² b`, and take a tight frame `e_u` of 6.1.49 with squared norm at most `hk²` at every automorphism of `ℂ`. {lean lines 489-497}
2. Let `c_u = n_Aut ⟨glue e_u, φ⟩` and `B = exp(2A) ‖φ‖_σ²`. Cauchy–Schwarz for conjugates, the gluing bound at `σ′` and the frame bound at `σ′` give `‖σ(c_u)‖ ≤ n_Aut hk √B`. {lean lines 498-512}
3. Put `ζ = Σ_u c_u e_u`. Values of `σ ∘ e_u` have squared Gram norm `≤ hk²`, so by scaling and the triangle inequality those of `σ ∘ ζ` have Gram norm at most the frame size times `n_Aut hk² √B`. {lean lines 513-528}
4. Squaring and summing over the pairs, `‖ζ‖_σ²` is at most the number of pairs times `(the frame size · n_Aut hk²)²`, times `B`. {lean lines 529-534}
5. By 6.1.50, `U_1 φ = glue ζ`. The gluing bound and 6.1.52 then give `‖U_1 φ‖_σ² ≤ exp(2A) exp(2A) B = exp(3A)² ‖φ‖_σ²`. {lean lines 535-542}

## About this proof
This is the norm bound that the comparison operator must satisfy (6.1.54), with `A = f m b log² b`. A tight frame writes `U_1` as a sum of operators of rank one, so each coefficient is one inner product, and Cauchy–Schwarz bounds it. The total `exp(6A)` collects three factors of `exp(2A)`: the gluing bound inside each coefficient, the gluing bound for `glue ζ`, and the count of 6.1.52. The frame bound is needed at every automorphism, not only at `σ`, because Cauchy–Schwarz for conjugates measures the glued frame tuple at `σ′ = conj ∘ σ ∘ conj`. Its user is Theorem 6.1.54, which collects the properties of the operators `U_ϑ`.

## Not opened
- The proofs of 6.1.49, 6.1.50, 6.1.52, 6.2.352 and of Cauchy–Schwarz for conjugates.
- The integrality property of the tight frame in 6.1.49, which this proof does not use.
- The definitions of the gluing map, the descent pair, the classes and the chosen group order, beyond the words above.
