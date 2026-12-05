## What this proof uses
- Standing assumptions: admissible data `D` with principal level `M = D.M`, a lift index `j` and a twist `ϑ` (1.3.244); the hermitian space `W_j` of lift `j`, the space `V_j` and the definite space `V°`; a good form `y` on `W_j` (3.2.485). {lean New.Rows.twistFactor_mul_inner_adjoint_glue} {lean New.Data.Twist} {lean New.Data.goodForms}
- Tuples (6.2.303, 6.2.100): a tuple `ζ` of forms on `V°` has one copy `ζ_i` for each choice `i`. {lean New.Data.FormTuples} {lean New.Data.ChoiceIndex}
- The maps (5.1.7, 6.2.333): `Θ_ϑ` is the theta lift at the twist `ϑ` from good forms on `W_j` to forms on `V_j`, and `glue_ϑ` the gluing map from tuples of forms on `V°` to forms on `V_j`, with adjoint `glue_ϑ*`. {lean New.Data.goodLift} {lean New.Rows.glue}
- The integral formula (6.2.340): `⟨ζ, glue_ϑ* Θ_ϑ y⟩ = Σ_i M^(l₁) c_𝗀 #J̄¹ ∫ y(g) Ξ_{ϑ,i}(g) ⟨ζ_i, θ°(g, ·)⟩ dg`, over `U(W_j)` modulo its rational points, with the series `Ξ_{ϑ,i}` (6.2.323) and the pairing with the theta kernel `θ°` of `(W_j, V°)` (6.2.294); at the trivial twist, `c_𝗀` is the lattice scalar of `i`, `l₁` the denominator exponent and `J̄¹` the congruence group. {lean New.Rows.inner_adjoint_glue_goodLift_eq_sum_integral} {lean New.Rows.firstFactorPairing} {lean New.Data.thetaKernelPairing}
- The constants (6.2.320, 6.2.359): the number `c″` of the first factor, and `c°_i = M^(l₁) c_𝗀 #J̄¹ c″`. {lean New.Rows.firstFactorScale} {lean New.Rows.glueFactor}
- The twist factor (6.2.327, 6.2.329): `c′_ϑ` is the number with `c′_ϑ Ξ_{ϑ,i}(g) = c″ F_i(g)` for every choice `i` and every `g`, where `F_i` (6.2.101) does not depend on the twist. {lean New.Rows.twistFactor} {lean New.Rows.twistFactor_mul_firstFactorPairing} {lean New.Data.choiceFn}

## Proof
1. By the integral formula, `c′_ϑ ⟨ζ, glue_ϑ* Θ_ϑ y⟩` is the sum over `i` of `c′_ϑ M^(l₁) c_𝗀 #J̄¹ ∫ y Ξ_{ϑ,i} ⟨ζ_i, θ°⟩`; compare the two sums term by term. {lean lines 1018-1019}
2. Writing `c°_i = M^(l₁) c_𝗀 #J̄¹ c″` and moving `c″` and `c′_ϑ` inside the integrals, it suffices that `c′_ϑ y Ξ_{ϑ,i} ⟨ζ_i, θ°⟩ = c″ y F_i ⟨ζ_i, θ°⟩` at every `g`. {lean lines 1020-1023}
3. This is the defining equation `c′_ϑ Ξ_{ϑ,i}(g) = c″ F_i(g)` multiplied by `y(g) ⟨ζ_i, θ°(g, ·)⟩`. {lean lines 1024-1028}

## About this proof
This lemma (6.2.361) is the step of the seesaw identity (6.2.364) that removes the twist. The integral formula (6.2.340) carries the twist in the series `Ξ_{ϑ,i}`, and the twist factor `c′_ϑ` is chosen so that `c′_ϑ Ξ_{ϑ,i} = c″ F_i` with `F_i` free of the twist. Multiplying by `c′_ϑ` therefore makes the right side independent of `ϑ`: it is the inner product of `ζ` with `Θ° y`, the period lift (6.2.362), which is how `inner_periodLift` (6.2.363) is obtained at `ϑ = 1`. The proof is bookkeeping of constants inside the integral; the analytic content is in the integral formula.

## Not opened
- The proof of the integral formula (6.2.340) and the construction of the twist factor (6.2.327) from the three exchanges.
- The definitions of the gluing map, the theta lift, the series `Ξ_{ϑ,i}`, the functions `F_i`, the theta kernel `θ°` and the lattice constants, beyond the words above.
