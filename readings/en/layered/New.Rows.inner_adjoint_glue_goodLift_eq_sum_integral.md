## What this proof uses
- Standing assumptions: admissible data `D` with principal level `M = D.M`, a lift index `j` and a twist `ϑ` (1.3.244); the hermitian space `W_j` of lift `j`, the space `V_j` and the definite space `V°`; a good form `y` on `W_j` (3.2.485). {lean New.Rows.inner_adjoint_glue_goodLift_eq_sum_integral} {lean New.Data.Twist} {lean New.Data.goodForms}
- Tuples (6.2.303, 6.2.100): a tuple `ζ` of forms on `V°` has one copy `ζ_i` for each choice `i`. {lean New.Data.FormTuples} {lean New.Data.ChoiceIndex}
- The maps (5.1.7, 6.2.333): `Θ_ϑ` is the theta lift at the twist `ϑ` from good forms on `W_j` to forms on `V_j`, and `glue_ϑ` the gluing map from tuples of forms on `V°` to forms on `V_j`, with adjoint `glue_ϑ*`. {lean New.Data.goodLift} {lean New.Rows.glue}
- The integrand (6.2.323, 6.2.294): the series `Ξ_{ϑ,i}` of the choice `i`, and the pairing `⟨ζ_i, θ°(g, ·)⟩` of `ζ_i` with the theta kernel `θ°` of `(W_j, V°)`. {lean New.Rows.firstFactorPairing} {lean New.Data.thetaKernelPairing}
- The constants at the trivial twist (6.2.313, 6.2.316): `l₁` is the denominator exponent and `J̄¹` the congruence group, of matrices modulo `ϖ²` that are `1` modulo `ϖ`, of the splitting of `V_j`, where `ϖ` generates the product of the chosen places; `c_𝗀` is the lattice scalar of `i`. {lean New.Rows.splittingV} {lean New.Rows.glueLattice}
- The single integral (6.2.338): `⟨ζ, glue_ϑ* Θ_ϑ y⟩ = ∫ y(g) · conj(descent of glue_ϑ ζ)(g) dg` over `U(W_j)` modulo its rational points, the descent being to `U(W_j)` for the pair of 3.2.488. {lean New.Rows.inner_adjoint_glue_goodLift_eq_integral} {lean New.Data.descentPair} {lean New.Space.quotMeasure}
- The descent expanded (6.2.337): its conjugate at `g` is `Σ_i Σ_{𝗎 ∈ J̄¹} M^(l₁) c_𝗀 Ξ_{ϑ,i}(g𝗎) ⟨ζ_i, θ°(g𝗎, ·)⟩`, where `g𝗎` is `g` times the lift of `𝗎`; the constants may be taken at any twist, here the trivial one. {lean New.Rows.conj_normalizedDescent_glue}
- Invariance (6.2.336): `y(g𝗎) = y(g)` for every `𝗎 ∈ J̄¹`, since the lifts of `J̄¹` lie in the level that fixes `y`. {lean New.Rows.goodForm_mul_liftMod_congruenceGroup}
- Decay (6.2.339): `y Ξ_{ϑ,i} ⟨ζ_i, θ°⟩` is a rapidly decreasing automorphic function. {lean New.Rows.mul_mul_thetaKernelPairing_mem_rapidFunctions}
- Integration modulo rational points: a continuous function of rapid decay is integrable, and the right translate `g ↦ F(gx)` of a continuous function `F` invariant on the left under the rational points has the same integral as `F` and is integrable exactly when `F` is. {lean New.Space.IsRapid.integrable} {lean New.Space.integral_comp_mul_right}

## Proof
1. For each choice `i`, write `I_i = y Ξ_{ϑ,i} ⟨ζ_i, θ°⟩` for the integrand and `a_i = M^(l₁) c_𝗀` for its constant at the trivial twist. The plan: both sides become `Σ_i Σ_{𝗎 ∈ J̄¹} a_i ∫ I_i`. {lean lines 509-517}
2. For `𝗎 ∈ J̄¹`, the translate `g ↦ I_i(g𝗎)` has the same integral as `I_i` and is integrable: `I_i` is continuous, invariant under the rational points and of rapid decay (6.2.339), so it is integrable, and right translation keeps both. {lean lines 518-526}
3. At each `g`, `y(g)` times the conjugate of the descent of `glue_ϑ ζ` is `Σ_i Σ_𝗎 a_i I_i(g𝗎)`: expand the conjugate by 6.2.337 at the trivial twist and replace `y(g)` by `y(g𝗎)` (6.2.336). {lean lines 527-533}
4. By 6.2.338, `⟨ζ, glue_ϑ* Θ_ϑ y⟩` is the integral of `y(g)` times that conjugate. {lean lines 534-537}
5. Put in step 3 and integrate the finite sum term by term, each term being integrable by step 2; by step 2 again each translated integral is `∫ I_i`, giving `Σ_i Σ_𝗎 a_i ∫ I_i`. {lean lines 538-540}
6. No term depends on `𝗎`, so the inner sum is `#J̄¹` copies: `Σ_i a_i #J̄¹ ∫ I_i`, which is the statement once `a_i` and `I_i` are written out. {lean lines 541-544}

## About this proof
This lemma (6.2.340) turns the single integral of 6.2.338 into one integral for each choice `i`, the form in which the twist factor lemma 6.2.361 uses it. The conjugate of the descent of a glued form is a sum, over the choices `i` and over `J̄¹`, of translates (6.2.337). The sum collapses because `y` is invariant under the lifts of `J̄¹` (6.2.336) and, over `U(W_j)` modulo its rational points, the integral of a continuous function invariant under the rational points does not change under right translation, so each element of `J̄¹` contributes the same integral and their number appears as the factor `#J̄¹`. Rapid decay (6.2.339) is what makes each integral finite, so that the sum may be integrated term by term.

## Not opened
- The proofs of 6.2.336, 6.2.337, 6.2.338 and 6.2.339.
- The definitions of the gluing map, the theta lift, the series `Ξ_{ϑ,i}`, the theta kernel `θ°`, the splitting of `V_j` and the lattice scalar, beyond the words above.
