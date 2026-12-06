## What this proof uses
- Standing assumptions: admissible data `D`, a lift index `j` and a twist `ϑ`; the hermitian space `W_j` of lift `j`, the space `V_j` and the definite space `V°`; a good form `y` on `W_j` (3.2.485). {lean New.Rows.isOrthogonalToFalseLifts_glue_periodLift} {lean New.Data.Twist} {lean New.Data.goodForms}
- The maps (5.1.7, 6.2.333): `Θ_ϑ` is the theta lift at the twist `ϑ` from good forms on `W_j` to forms on `V_j`; `glue_ϑ` is the gluing map from tuples `ζ` of forms on `V°`, one copy `ζ_i` for each choice `i`, to forms on `V_j`, with adjoint `glue_ϑ*`. {lean New.Data.goodLift} {lean New.Rows.glue} {lean New.Data.FormTuples} {lean New.Data.ChoiceIndex}
- False lifts: for a split place `w` off the level of the pair of `ϑ` and `j`, the false lifts at `w` are the forms on `V_j` in the image of `e₀` (the sum of the idempotents of the good tuple families) that are killed by the Hecke polynomial operator at `w`, taken at the lift's Hecke root at `w`, and are orthogonal to the range of `Θ_ϑ`. {lean New.DescentPair.falseLiftsAt} {lean New.Data.e₀} {lean New.Data.descentPair}
- Orthogonal to the false lifts: a form is orthogonal to the false lifts at every split place `w` off the level. {lean New.DescentPair.IsOrthogonalToFalseLifts}
- The period lift (6.2.362): `Θ° = c′_1 glue_1* Θ_1`, the subscript 1 marking the trivial twist and `c′_1` a number, a linear map from the good forms on `W_j` to tuples of forms on `V°`. {lean New.Rows.periodLift}
- Its inner products (6.2.363): for a good form `y` and a tuple `ζ`, `⟨ζ, Θ° y⟩ = Σ_i c°_i ∫ y(g) F_i(g) ⟨ζ_i, θ°(g, ·)⟩ dg`, the integral over `U(W_j)` modulo its rational points, with `c°_i` a number, `F_i` the function of the choice `i` and `θ°` the theta kernel of `(W_j, V°)`. {lean New.Rows.inner_periodLift} {lean New.Rows.glueFactor} {lean New.Data.choiceFn} {lean New.Data.thetaKernelPairing}
- False lifts pair to zero (6.2.358): if `φ` is a false lift at a split place `w` off the level, every copy `(glue_ϑ* φ)_i` has `⟨(glue_ϑ* φ)_i, θ°(g, ·)⟩ = 0` for every `g` in `U(W_j)`. {lean New.Rows.thetaKernelPairing_adjoint_glue_eq_zero}

## Proof
1. Fix a split place `w` off the level and a false lift `φ` at `w`; it is to show that `⟨φ, glue_ϑ(Θ° y)⟩ = 0`. {lean lines 1059-1059}
2. Moving `glue_ϑ` across as its adjoint, this is `⟨glue_ϑ* φ, Θ° y⟩`, which by the inner products of `Θ°` (6.2.363) for the tuple `ζ = glue_ϑ* φ` is `Σ_i c°_i ∫ y(g) F_i(g) ⟨(glue_ϑ* φ)_i, θ°(g, ·)⟩ dg`. {lean lines 1060-1062}
3. By 6.2.358 every pairing in these integrals is `0`, so the sum is `0`. {lean lines 1063-1063}

## About this proof
The period lift `Θ°` does not depend on the twist, but the gluing map and the false lifts are defined using it; this shows that gluing `Θ° y` with any twist `ϑ` lands orthogonal to the false lifts of `ϑ`. The adjoint moves the gluing map onto the false lift, and the inner product with `Θ° y` becomes integrals of the pairings of the copies of `glue_ϑ* φ` with the theta kernel. Those pairings vanish by 6.2.358, where the work is done. Its user is 6.1.46, which shows that the comparison operator takes lifts to forms orthogonal to the false lifts.

## Not opened
- The proofs of 6.2.358 and of the formula for the inner products (6.2.363).
- The definitions of the theta lift, the gluing map, the theta kernel and the Hecke polynomial operator, beyond the words above.
