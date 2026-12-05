## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; spaces `W`, `W′` and `V` over `E`, with `V` definite of rank `n` and `W` of rank `r`; an automorphic function `Y` on `U(V)`; an automorphic character `ω`; a set `A` of finite places apart from the set `Ā` of their conjugates. {lean New.SiegelWeil.descentsVanish_add_planes} {lean New.AutChar}
- Vanishing descents: for every datum `f` on `Hom(W, V)` that is the vacuum at the finite places off `A` and `Ā`, `g ↦ ∫_{[U(V)]} θ_f(g, h) Y(h) dh` is zero, with `θ_f` the theta kernel twisted by the character at `det h`. {lean New.SiegelWeil.DescentsVanish}
- Splittings: `W′` is `W` plus `l` hyperbolic planes, by a Witt decomposition with isotropic frames and an embedding of `W`, which is adapted: orthonormal at the infinite places and integral at the finite places. {lean New.Space.Splitting} {lean New.Exchange.IsBaseAdapted}
- The place: `w` is split (`w̄ ≠ w`) and off `A` and `Ā`; the base change of `ω` is unramified at `w̄`; `q` is the order of the residue field at `w`, and `q > 1`. {lean New.CharUnramifiedAt} {lean New.FinPlace.q} {lean New.FinPlace.one_lt_q}
- The function at `w`: `Y` is spherical at `w` (fixed by the integral elements that are `1` away from `w` and `w̄`) and killed by the Hecke polynomial `Σ_i (−X)^i q^(i(i−1)/2) T_{w,i}` at a point `X` with `|X| = (√q^r q^(n−r−1))⁻¹`; the ranks satisfy `2r + 2l + 3 < n`. {lean New.sphericalAt} {lean New.heckePolyOp}
- The character `υ`: the character of the Weil data, restricted to the norm-one ideles; its finite part is unramified at every finite place. {lean New.WeilData.upsilonU1} {lean New.WeilData.charUnramifiedAt_upsilon}
- Special data: to show that the descents of `Y` vanish for the data that are the vacuum off `A` and `Ā`, it is enough to test the data `v_P ⊗ Ψ ⊗ vac`, the vacuum acted on by a Schwartz–Bruhat function `Ψ` above `A` and by the Fock vector `v_P` of a polynomial `P`. {lean New.SiegelWeil.DescentsVanish.of_schrodingerOp}
- Projections: for a set `T` of finite places, `P^T` is the mean of the finite Heisenberg operators above `T` and its conjugates; it commutes with the Fock vector, and fixes `Ψ ⊗ vac` when `T` is off `A` and `Ā`. {lean New.Space.projOn} {lean New.Space.projOn_integrated} {lean New.Space.projOn_schrodingerOp_vacElem}
- No planes (6.3.110): if `W′` is `W` plus no planes and the descents of `Y` to `W` vanish, so do those to `W′`. {lean New.SiegelWeil.DescentsVanish.of_isEmpty}
- Splitting off one plane: an adapted splitting of `W′` over `W` with `l` planes gives an adapted splitting of `W′` with one plane over `W` plus `l − 1` planes, the latter split over `W` tautologically. {lean New.Exchange.exists_isBaseAdapted_comp_removePlanes} {lean New.Exchange.removePlanes}
- Bounded descents (6.3.106): if `W′` is `W` plus one plane, adapted, and the descents of `Y` to `W`, twisted by a character `ξ`, vanish for the data that are the vacuum off `A` and `Ā`, then the descent of `Y` to `W′`, twisted by `ξ υ`, by a datum `v_P ⊗ Ψ ⊗ vac` is bounded. {lean New.SiegelWeil.DescentsVanish.bddAbove_lift}
- Hecke vanishing (6.3.109): let `Y` be spherical at `w` and killed by the Hecke polynomial at `X`, the base change of a character `χ` unramified at `w̄`, a datum vacuum at `w̄`, and `d` the rank of `W′`. {lean New.SiegelWeil.lift_eq_zero_of_heckePolyOp_eq_zero}
- Hecke vanishing, the conclusion (its doc-string's `k` is `n − d`): if `√q^(2n−d) |X| ≤ 1` and `√q^(n+d+2) |X| ≤ 1`, and the descent of `Y` to `W′`, twisted by `χ`, by the datum is bounded, then it is zero. {lean New.SiegelWeil.lift_eq_zero_of_heckePolyOp_eq_zero}

## Proof
1. Induct on `l`; for `l = 0`, `W′` is `W` plus no planes, and the conclusion is no planes (6.3.110). {lean lines 446-448}
2. For `l ≥ 1`, assume the claim for `l − 1` planes; by special data it is enough that the descent of `Y` to `W′`, twisted by `χ = ω υ^l`, by a datum `φ = v_P ⊗ Ψ ⊗ vac` is zero. {lean lines 449-453}
3. The hypotheses of Hecke vanishing other than the sizes. {lean lines 454-466}
   1. Split off one plane: `W′` is `W″` plus one plane, with an adapted splitting, `W″` being `W` plus `l − 1` planes. {lean lines 454-457}
   2. The induction hypothesis (its rank condition follows from the one for `l`; the tautological splitting of `W″` is adapted) gives vanishing descents to `W″`, twisted by `ξ = ω υ^(l−1)`. So bounded descents (6.3.106) bound the descent by `φ`, twisted by `ξ υ = χ`. {lean lines 458-461}
   3. The base change of `χ` is unramified at `w̄`, as those of `ω` and `υ` are; and `φ` is fixed by `P^T` for `T = {w̄}`, off `A` and `Ā`, so it is the vacuum at `w̄`; `W′` has rank `d = r + 2l`. {lean lines 462-466}
4. Here `|X|⁻¹ = √q^(2n−r−2)` and `√q ≥ 1`, so `√q^j |X| ≤ 1` whenever `j ≤ 2n − r − 2`; this holds for `j = 2n − d` as `l ≥ 1`, and for `j = n + d + 2` as `2r + 2l + 3 < n`. {lean lines 467-474}
5. So Hecke vanishing (6.3.109) gives that the descent by `φ` is zero. {lean lines 475-477}

## About this proof
This adds the hyperbolic planes one at a time, each new plane multiplying the twist by `υ`. For one more plane, the vanishing below makes the descent one plane up bounded (6.3.106), and the Hecke polynomial at `w`, at a point `X` that small, forces a bounded descent to be zero (6.3.109). The rank condition `2r + 2l + 3 < n` is exactly the second size condition at the top plane. Its user, the vanishing of the descents of the conjugate coefficient to `W ⊕ ℍ^K` (6.3.113), applies it at a split place `w` with `#K` planes.

## Not opened
- The proofs of 6.3.106, 6.3.109, 6.3.110, special data and the splitting of one plane.
- The definitions of Weil data and `υ`, theta kernels, the Fock vector, Schwartz–Bruhat functions and the Hecke operators `T_{w,i}`, beyond the words above.
