## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; a descent pair `O`: index sets `r`, `n`, an embedding `ι : r → n`, a space `W` of rank `r`, the standard definite space `V` of rank `n`, the chosen places and the places of a set `Q`; a form `y` on `V` of `O`'s weight and level, a linear functional `u` on its values, a polynomial `P` and an adelic point `g` of `U(W)`. {lean New.DescentPair.descentPairing_eq_zero_of_not_hasIntegralBlockRatio} {lean New.DescentPair} {lean New.LevelPlaces.placeAt}
- Hypotheses: `χ_w ≠ 1` at every place `w` of `Q`, `χ_w` the tame part of the character of `U(1)` of `O`; the hyperplane sums annihilate `y`; a point `z` has no integral block ratio at some place `w` of `O`; and `ν` is a finite idele. {lean New.DescentPair.HyperplaneSumsAnnihilate}
- Hyperplane sums: for rows `λ_w` over the residue fields at the chosen places, not all zero, the product over the chosen places of the sums `Σ χ_w(det s)⁻¹ s` over the invertible `s = 1 + v λ_w`, `v` any column, kills `y`. {lean New.DescentPair.HyperplaneSumsAnnihilate}
- Integral block ratio (6.3.27): a point `z` is an `n × r` matrix of finite adeles; its component at a place `w` has an integral block ratio when its block `z′` of the rows `ι` is invertible and `z″ z′⁻¹` is integral, `z″` the other rows, and `≡ 0` modulo `w` if `w` is chosen. {lean New.HasIntegralBlockRatio} {lean New.DescentPair.matrixAt}
- The pairing: `B(Ψ, y)` is the value at `g` of the descent of `Ȳ` by the datum `v_P ⊗ Ψ ⊗ vac`, `Ȳ` the conjugate of the matrix coefficient of `y` for `u` and `v_P` the Fock vector of `P`; it is linear in `Ψ` and conjugate linear in `y`. {lean New.DescentPair.descentPairing}
- Classes: `1_C` is the indicator of the class `C` of `z` modulo `ν` at the places of `O`: the points `ξ` with `ν⁻¹(ξ − z)` integral at each of them. {lean New.cosetIndicator}
- Annihilating rows (6.3.28, 6.3.32): if the component of `z` at `w` has no integral block ratio, some integral row `(λ, λ′)` has `λ z′ + λ′ z″ = 0`, `λ ≢ 0` modulo `w`, and `λ′ ≡ 0` modulo `w` unless `w` is chosen. {lean New.exists_isAnnihilatingRow_of_not_hasIntegralBlockRatio} {lean New.IsAnnihilatingRow}
- Hyperplane groups (6.3.20): for a row `λ₀` over a field, the invertible matrices `1 + v λ₀`, `v` any column, form a group. {lean New.hyperplaneGroup}
- Block actions (6.3.87): for `s` in `GL_r` of the residue field at `w`, `s · y` is `χ_w(det s)⁻¹ s y` at a chosen place, `s` acting on the forms, and `χ_w(det s)⁻¹ y` at a place of `Q`. {lean New.DescentPair.blockAction} {lean New.DescentPair.formAction}
- Lifts (6.3.94): for `(λ, λ′)` as above, `λ₀` the reduction of `λ` modulo `w` and `s` in the group of `λ₀`, some `h` in the maximal level fixes the components of `z` at the places of `O`, and right translation by `h` takes `y` to `s · y`. {lean New.DescentPair.exists_leftMul_eq_and_blockAction_eq} {lean New.stdLevel}
- Invariance (6.3.80): for `h` in the maximal level, `Ψ` Schwartz–Bruhat at the places of `O` and `y′` the right translate of `y` by `h`, `B(Ψ(h⁻¹ ·), y′) = B(Ψ, y)`. {lean New.DescentPair.descentPairing_translate}
- Fixed classes: an `h` in the maximal level that fixes the components of `z` at the places of `O` has `1_C(h⁻¹ ·) = 1_C`. {lean New.DescentPair.cosetIndicator_leftMul_inv_of_fixed}
- Sums of block actions (6.3.93): if `χ_w ≠ 1` on `Q` and the hyperplane sums annihilate `y`, then at each place `w` of `O` and for each nonzero row `λ₀` over its residue field, the sum of `s · y` over the group of `λ₀` is `0`. {lean New.DescentPair.sum_blockAction_eq_zero}

## Proof
1. As the component of `z` at `w` has no integral block ratio, 6.3.32 gives an annihilating row `(λ, λ′)`; its reduction `λ₀` modulo `w` is not `0`. {lean lines 1442-1444}
2. For each `s` in the group of `λ₀`, 6.3.94 gives `h` fixing the components of `z` and taking `y` to `s · y`. As `h` fixes `1_C`, 6.3.80 gives `B(1_C, s · y) = B(1_C, y)`. {lean lines 1445-1451}
3. So `B(1_C, y)` times the order of the group is the sum of the `B(1_C, s · y)`, which is `B(1_C, Σ s · y) = 0` by 6.3.93. The order is not `0`, so `B(1_C, y) = 0`. {lean lines 1452-1455}

## About this proof
This is the case of the bottom of the tower where `z` has no integral block ratio at some place `w` of `O`. A row that kills the component of `z` at `w` and is not `≡ 0` there gives a group of matrices `1 + v λ₀` over the residue field. Each lifts to an element of the maximal level that fixes the class of `z` and acts on `y` as `s · y`, so the pairing with the indicator of the class takes the same value at every `s · y`. Their sum is `0`: by the hyperplane sums at a chosen place, and by the character sum, as `χ_w ≠ 1`, at a place of `Q`. Its user is `New.DescentPair.descentsVanish_of_hyperplaneSumsAnnihilate` (6.3.96), where the other case, 6.3.86, uses the block descents.

## Not opened
- The proofs of 6.3.32, 6.3.80, 6.3.93, 6.3.94 and of the fixed classes.
- The definitions of descent pairs beyond the fields above, the forms of the weight and level of `O`, the descent, the Fock vectors, the maximal level, the right translation and Schwartz–Bruhat functions, beyond the words above.
