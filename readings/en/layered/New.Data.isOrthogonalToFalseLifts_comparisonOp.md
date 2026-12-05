## What this proof uses
- Standing assumptions: data `D` with `m` lifts; a lift index `j`, `1 ≤ j ≤ m`; a twist `ϑ`; the theta lift `Θ_ϑ` of the good forms on `W_j` to the forms on `V_j`, whose datum is the descent pair of `ϑ` and `j`. {lean New.Data.isOrthogonalToFalseLifts_comparisonOp} {lean New.Data.goodLift}
- The operator (6.1.42): `U_ϑ = #GL(rt) hk² glue_ϑ glue_ϑ*` on the forms on `V_j`, with `glue_ϑ` the map that builds a form on `V_j` from a tuple of forms on `V°`, `#GL(rt)` the order of the chosen group and `hk` the hook number of the weight of the forms on `V°`. {lean New.Data.comparisonOp} {lean New.Data.chosenGroupOrder} {lean New.Rows.glue} {lean New.Rows.hookNumberMinus}
- False lifts: for a split place `w` off the level of the pair, the false lifts at `w` are the forms in the image of `e₀` (the sum of the idempotents of the good tuple families, acting through the group algebra) that are killed by the Hecke polynomial operator at `w`, taken at the lift's Hecke root at `w`, and are orthogonal to the range of `Θ_ϑ`. {lean New.DescentPair.falseLiftsAt} {lean New.Data.e₀}
- Orthogonal to the false lifts: a form is orthogonal to the false lifts at every split place `w` off the level. {lean New.DescentPair.IsOrthogonalToFalseLifts}
- The adjoint on lifts (6.1.44): `glue_ϑ* Θ_ϑ y = c′_ϑ⁻¹ Θ° y` for good forms `y` on `W_j`, with `c′_ϑ` the twist factor (6.2.327) and `Θ°` the period lift (6.2.362). {lean New.Data.adjoint_glue_goodLift} {lean New.Rows.twistFactor} {lean New.Rows.periodLift}
- Glued period lifts (6.2.365): for every good form `y` on `W_j`, `glue_ϑ(Θ° y)` is orthogonal to the false lifts. {lean New.Rows.isOrthogonalToFalseLifts_glue_periodLift}

## Proof
1. Write the lift `z` as `Θ_ϑ y` for a good form `y` on `W_j`. {lean lines 258-258}
2. Unfolding `U_ϑ` and using 6.1.44, `U_ϑ z = #GL(rt) hk² c′_ϑ⁻¹ glue_ϑ(Θ° y)`. {lean lines 259-262}
3. At each split place `w` off the level, the forms orthogonal to the false lifts at `w` form a subspace; `glue_ϑ(Θ° y)` lies in it by 6.2.365, hence so does its multiple `U_ϑ z`. {lean lines 263-265}

## About this proof
This is the clause of the comparison operator that takes lifts to forms orthogonal to the false lifts. On a lift `Θ_ϑ y` the adjoint of the gluing map gives the period lift `Θ° y` up to the factor `c′_ϑ⁻¹`, so `U_ϑ Θ_ϑ y` is a multiple of the glued period lift `glue_ϑ(Θ° y)`. That glued form is orthogonal to the false lifts by 6.2.365, and orthogonality to a fixed space survives scalar multiples. Its only user is the comparison operator (6.1.54).

## Not opened
- The proofs of 6.1.44 and 6.2.365.
- The gluing map, the period lift, the Hecke polynomial operator and `e₀`, beyond the words above.
