## What this proof uses
- Standing assumptions: a Frobenius cycle `T` with `N ≥ 1` letters `s ∈ ℤ/N`, alternately even and odd, and `P = T.P > 1` (3.6.19), with `q = P^N`; real vectors indexed by pairs `(j, s)` of `j < k`, for a natural number `k ≥ 1`, and a letter `s`. The lemma is stated for a root index below `k`, which only forces `k ≥ 1`: with bound `0` the cone does not depend on it. {lean New.FrobeniusCycle} {lean New.FrobeniusCycle.P} {lean New.FrobeniusCycle.one_lt_P}
- Cone and slab (3.6.364, 3.6.344): the cone `C₀` of real vectors whose defect, a linear form given by the defect weights of `T`, is at most `0` along every simple root `(j, j + 1)` at every letter; the slab `Σ(D)` of vectors with nonnegative entries whose degree in each letter `s` lies in `[D(s) − 1, D(s)]`. {lean New.FrobeniusCycle.defectCone} {lean New.degreeSlab} {lean New.FrobeniusCycle.defectWeight}
- The step map (3.6.343): with trivial permutations, it sends `ν` to the vector `u` with `u(j, s) = ±(P ν(j, s + 1) − ν(j, s))`, with the sign `+` at even letters. {lean New.permStep}
- The Pieri cone (3.6.345): the vectors `ν` with `P ν(j + 1, s + 1) ≤ ν(j, s)` at even letters `s` and `ν(j + 1, s) ≤ P ν(j, s + 1)` at odd ones, for all `j + 1 < k`. {lean New.pieriCone}
- Cone and step map (3.6.393): the step image of `ν` lies in `C₀` if and only if `ν` lies in the Pieri cone. {lean New.FrobeniusCycle.permStep_mem_defectCone_iff}
- The share of a cone (3.6.361): for `P > 1` and any set `Ω` whose preimage under the step map is the Pieri cone, `F` times the volume of `Ω ∩ Σ(D)` is the volume of `Σ(D)`, where `F = ∏_{l<k} (q^(l+1) − 1)/(q − 1)`. {lean New.prod_mul_volume_real_inter_degreeSlab}

## Proof
1. Apply the share of a cone with `Ω = C₀`: `P > 1` by 3.6.19, and the preimage of `C₀` under the step map is the Pieri cone by 3.6.393. {lean lines 919-919}

## About this proof
This says that the defect cone `C₀` fills exactly the share `1/F` of every slab, where `F = ∏_{l<k} (q^(l+1) − 1)/(q − 1)` is the number of complete flags in a space of dimension `k` over the field with `q` elements. The proof is a change of variables: the defect conditions on `u = step(ν)` are Pieri's inequalities on `ν`, so the general share lemma 3.6.361 applies to `C₀`. `F` depends only on `k` and `q`. For `k = 1` there are no simple roots, so `C₀` is the whole space and `F = 1`. Its user is 3.6.395, where `F` bounds the parahoric index times the flags of the Levi subgroup.

## Not opened
- The proofs of the share of a cone (3.6.361) and of 3.6.393.
- The definitions of the Frobenius cycle and the defect weights, beyond the words above.
