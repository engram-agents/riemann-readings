## What this proof uses
- Standing assumptions: a prime `ℓ` invertible in `A`, an absolutely integrally closed local domain; tests over `A`; a compared theory `D` along `g` into them. For a functor `Y` from tests over `A` to sets, `ℤ[Y]` is the free abelian group on its values, and `Y°` its part over the tests in which the maximal ideal of `A` generates the unit ideal. {lean New.Variety.ComparedTheory.isFiniteLerayHirsch_offClosedFibre_sup_testUnitLocus_preimage} {lean New.Variety.TestOver} {lean New.Variety.relFreeAb} {lean New.Variety.offClosedFibre}
- The hypotheses: `D` is good at `ℤ[pt]/ℤ[pt°]`, `pt` the one-point functor; `S` is an `A`-algebra, and `e` presents `S[Z]` as the polynomial ring `A[X_1, …, X_d]`; `(f, h)` is a standard étale pair over `S`: `f` is monic and `f′ p₁ + f p₂ = hⁿ` for some polynomials `p₁`, `p₂` and some `n`, `f′` the derivative of `f`; the proof uses only `f` and `h`. {lean New.Variety.ComparedTheory.isFiniteLerayHirsch_offClosedFibre_sup_testUnitLocus_preimage}
- The conclusion: `D` is good at `ℤ[G]/ℤ[U]`, for `G` the unit locus of `h` in `Hom_A(S[Z], −)` and `U` the part of `G` where `f` is a unit or that lies in `G°`. {lean New.Variety.ComparedTheory.isFiniteLerayHirsch_offClosedFibre_sup_testUnitLocus_preimage} {lean New.Variety.testSpec} {lean New.Variety.testUnitLocus}
- Good: `D` is good at a functor (finite Leray–Hirsch) if the Leray–Hirsch map of the comparison classes of `D` is a bijection from the families, one per class, of elements of its total Ext into the locally constant `ℤ/ℓ`-functions onto the total Ext of its pullback along `g` into `D`'s coefficient, and its total Ext into those functions is finite. {lean New.Variety.ComparedTheory.IsFiniteLerayHirsch}
- Unit loci (`testUnitLocus`): for `a ∈ S[Z]`, the points `ψ` of `Hom_A(S[Z], −)` with `ψ(a)` a unit. {lean New.Variety.testUnitLocus}
- Lines (`affineToLines`, `projLinePow`): `e` gives the map `Hom_A(S[Z], −) → (ℙ¹)^d` sending `ψ` to the points `(ψ(e(X_i)) : 1)`; it is a monomorphism, as `ψ` is determined by its values at the `e(X_i)`. {lean New.Variety.affineToLines} {lean New.Variety.projLinePow}
- Principal opens (`isFiniteLerayHirsch_principal_open`): if `D` is good at `ℤ[pt]/ℤ[pt°]`, then for each `a ∈ S[Z]` it is good at `ℤ[(ℙ¹)^d]/ℤ[W_a]`, `W_a` the union of the image of the unit locus of `a` and `((ℙ¹)^d)°`. {lean New.Variety.ComparedTheory.isFiniteLerayHirsch_principal_open}
- A triple (`relFreeAb.shortExact_triple`): for a monomorphism `u : V′ → V` and `U′ ⊆ V`, `0 → ℤ[V′]/ℤ[u⁻¹U′] → ℤ[V]/ℤ[U′] → ℤ[V]/ℤ[u(V′) ∪ U′] → 0` is exact. {lean New.Variety.relFreeAb.shortExact_triple}
- Short exact sequences (`isFiniteLerayHirsch_of_shortExact`): in a short exact sequence of functors from tests to abelian groups, if `D` is good at the middle and the last term, it is good at the first. {lean New.Variety.ComparedTheory.isFiniteLerayHirsch_of_shortExact}

## Proof
1. For `x ∈ S[Z]`, let `j_x` be the unit locus of `x` mapped to `(ℙ¹)^d`, and `W_x` the union of the image of `j_x` and `((ℙ¹)^d)°`; `j_x` is a monomorphism, an inclusion followed by the map of Lines. {lean lines 625-632}
2. The image of `j_h` together with `W_{hf}` is `W_h`, as `hf` is a unit only where `h` is and both contain `((ℙ¹)^d)°`. {lean lines 633-636}
3. The preimage of `W_{hf}` under `j_h` is `U`: as `j_h` is injective, on `G`, where `h` is a unit, `hf` is a unit exactly where `f` is, and `((ℙ¹)^d)°` pulls back to `G°`. {lean lines 637-643}
4. The triple for the monomorphism `j_h` and `W_{hf}` has first term `ℤ[G]/ℤ[U]` by step 3, and its others are good by the principal opens for `hf` and, by step 2, for `h`; so `D` is good at `ℤ[G]/ℤ[U]`. {lean lines 644-646}

## About this proof
This is the unit-loci step of `isFiniteLerayHirsch_standard_etale`: the affine piece `G` with the part `U` where `f` is a unit or away from the special fibre. The work is in the principal opens, which is Alexander duality for a principal open set of affine space, embedded in `(ℙ¹)^d`. This proof embeds `G` in `(ℙ¹)^d` through the presentation `e`, and reads `(G, U)` off two principal opens, of `h` and of `hf`, through the exact triple: a pair is good when the two pairs on `(ℙ¹)^d` are. Its user is `isFiniteLerayHirsch_standard_etale`.

## Not opened
- The proofs of the principal opens, the exact triple and short exact sequences.
- The definitions of tests, compared theories, the comparison classes and total Ext, and the projective line, beyond the words above.
