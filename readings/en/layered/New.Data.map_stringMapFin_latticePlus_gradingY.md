## What this proof uses
- Standing assumptions: admissible data `D` with CM field `E` and `ϱ`; for `i ≤ 2ϱ + 1` the grading of `Y_i` presents it, over `N`, as a part with a last vector plus a string of `2ϱ + 1 − i` vectors, with one constant for every `i`; `k` with `k + 1 ≤ 2ϱ + 1`. {lean New.Data.map_stringMapFin_latticePlus_gradingY} {lean New.Data.gradingY}
- Lattices and the shift: the lattice of `1` is the vectors with integral coordinates in the finite frame; `Λ⁺` is its projection to the span of the string, and `Λ⁻` its intersection with that span. The finite string map `sh` kills the part and sends each string vector to a multiple of the one with the same number, if there is one. {lean New.Grading.latticePlus} {lean New.Grading.latticeMinus} {lean New.Grading.stringMapFin}
- The ideles (3.2.471, 3.2.473): `𝔞 = α/c̄`, with `α` the finite idele of the Weil data and `c` the chosen idele; `π_N` is the principal idele of `D.piN`, with `N = π_N π̄_N`, a uniformiser at the places of `D.piNPlaces`, a unit elsewhere, and no place there has its conjugate there. {lean New.Data.ideleA} {lean New.Data.piNIdele} {lean New.Data.isSplitSquarefree_piNIdele}
- The graded basis (3.3.177): for `i ≤ 2ϱ + 1` the finite frame of `Y_i` is the graded basis with `𝔞`, `π_N` and the scale `(𝔞/𝔞̄)^⌊(m − i + 1)/2⌋`, `m` the number of lifts, times an element of `GL(Ô)`. {lean New.Data.spansLattice_gradingY} {lean New.Grading.SpansLattice} {lean New.Data.latticeScale} {lean New.divStar}
- Lifts (3.2.446): the number of lifts is `m = 2ϱ + 2`. {lean New.Data.m_eq_two_mul_varrho_add_two}
- The constant (3.3.176): at each finite place, the constant of each `Y_i` has the valuation of `𝔞 𝔞̄`. {lean New.Data.v_gradingY_genericConst_eq_ideleA_mul_star}
- The general shift (3.3.80): let two gradings over one `N = π_N π̄_N` (split squarefree), each shaped like `Y_i` with a string of `s`, then `s − 1`, vectors, share one constant, of the valuations of `𝔞 𝔞̄`, and have frames that are graded bases with `𝔞`, `π_N` at scales `(𝔞/𝔞̄)^⌊(s + 2)/2⌋` and `(𝔞/𝔞̄)^⌊(s − 1 + 2)/2⌋` up to `GL(Ô)`. Then `sh Λ⁺ = 𝔞 Λ′⁻`, `Λ′⁻` for the second. {lean New.Grading.SpansLattice.map_stringMapFin_latticePlus}

## Proof
1. For each `i ≤ 2ϱ + 1`, the frame of `Y_i` is the graded basis at the scale `(𝔞/𝔞̄)^⌊(2ϱ + 1 − i + 2)/2⌋` up to `GL(Ô)`: this is 3.3.177, as `2ϱ + 1 − i + 2 = m − i + 1` by `m = 2ϱ + 2`. {lean lines 1048-1051}
2. The general shift, applied at `i = k` and `i = k + 1` with `π_N` split squarefree, the constant shared by definition and its valuation (3.3.176), gives `sh Λ_k⁺ = 𝔞 Λ_{k+1}⁻`. {lean lines 1052-1053}

## About this proof
This is the shift of the standard lattice: one step along the string, the finite string map takes the projection of the lattice of `1` onto `𝔞` times the intersection of the next one. The work is in the general shift (3.3.80); here the data's gradings are fed to it, through the graded basis of each `Y_i`. Its user, 3.3.367, combines it with the sandwich (3.3.95) to turn the upper lattice bound at stage `k` into the lower bound at stage `k + 1`.

## Not opened
- The proofs of 3.3.80, 3.3.177, 3.3.176, 3.2.473 and 3.2.446.
- The definitions of the gradings and the spaces `Y_i`, the graded basis, the string map and the Weil data, beyond the words above.
