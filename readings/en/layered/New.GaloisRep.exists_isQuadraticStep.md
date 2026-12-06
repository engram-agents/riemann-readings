## What this proof uses
- Square root of `−1`: as `E` has a primitive 5040th root of unity, its integers contain an `i` with `i² = −1`. {lean New.HasPrimitiveRoot5040.exists_mul_self_eq_neg_one}
- Powers of places: let `s` be the norm of the ideal `(4)` of `E`. No power `w^s` of a finite place `w` contains `4`: otherwise the norm of `w^s`, at least `2^s > s`, would divide the norm of `4`, which is `s`. {lean New.GaloisRep.four_notMem_pow_absNorm_span_four}
- A norm that is a uniformiser: for `R ≠ 0` divisible by `4` and `ν ≠ 0` there are `D ≡ −1` modulo `R`, an integer `α` of `E` with `α ᾱ = D`, and a finite place `P` prime to `ν` at which `−D` is a uniformiser. {lean New.GaloisRep.exists_norm_uniformiser}
- A real twist: if `ν ≥ 1`, `s ≥ 1`, `α ᾱ = D` and `D ≡ −1` modulo `w^s` for every `w ∣ ν`, there is an integer `τ ≠ 0` of `E` with `τ̄ = τ` such that at each `w ∣ ν` either `α τ` is the inverse of a square modulo `w^s`, or `w̄ = w` and `w` is prime to `2 α τ`. {lean New.GaloisRep.exists_real_twist}
- Square roots: every element of `Ω` has a square root, and complex conjugation of `Ω` restricts to that of `E`. If `i² = −1`, `τ̄ = τ ≠ 0`, `α ᾱ = D`, `η² = α τ` and `η̄² = ᾱ τ`, then `y = (i/τ) η η̄` has `y² = −D`. {lean New.Variety.IsAbsIntegrallyClosed.exists_pow_eq} {lean New.cmConj_algebraMap} {lean New.GaloisRep.sq_eq_neg_natCast_of_sq_eq_mul}
- The quadratic character of `η`: for `η ≠ 0` with `η² ∈ E` there is a `ℚ/ℤ`-valued character `χ` of `Gal(Ω/E)` with `χ(g) = 0` if `g η = η` and `χ(g) = 1/2` otherwise, so `2χ = 0`. {lean New.GaloisRep.exists_qzChar_of_sq_eq}
- Symmetrising it: for that `χ`, with `η²` an integer of `E`, `η̄²` its conjugate and `λ ≠ 0` in `E`, `χ(g) + χ(gᶜ) = 0` exactly when `g` fixes `λ η η̄`: both say that `g` has the same sign on `η` and on `η̄`. {lean New.GaloisRep.symmetrise_apply_eq_zero_iff}
- The local test: let `A` be a place of `Ω` over a place `w` of `E` with `4 ∉ w^s`. If `z`, `u` are integers of `E` with `ϑ² = z` and `1 − z u² ∈ w^s`, the decomposition group at `A` fixes `ϑ`; it contains the inertia group at `A`. {lean New.GaloisRep.apply_sqrt_eq_self_of_mem_pow} {lean New.GaloisRep.inertiaGroup_le_decompGroup}
- Fixing `η` over `ν`: with `η² = α τ` and either alternative of the real twist at `w`, the inertia group at `A` fixes `η` (in the second case `η²` and `2` are units at `A`). If `w` is split (`w̄ ≠ w`), only the first case occurs, and the decomposition group at `A` fixes `η`. {lean New.GaloisRep.apply_eq_of_mem_inertiaGroup_of_sq_eq} {lean New.GaloisRep.apply_eq_of_mem_decompGroup_of_sq_eq}
- Inertia at a uniformiser: if `z ≠ 0` is an integer of `E`, a uniformiser at `P`, and `y² = z`, some `σ` in the inertia group at a place of `Ω` over `P` sends `y` to `−y`. {lean New.GaloisRep.exists_mem_inertiaGroup_smul_eq_neg}
- Steps from characters: if `p` is prime, `p χ = 0`, and `g ↦ χ(g) + χ(gᶜ)` is nonzero and kills the inertia groups above `p`, then the fixed field of its kernel, with the idele character of `χ`, is a step over `E` of degree `p`. {lean New.isStep_stepField}
- Generation: let `χ` be the quadratic character of some `η`, `P` prime to `ν`, and `σ` in the inertia group over `P` with `χ(σ) + χ(σᶜ) ≠ 0`. If a subgroup `H` contains the inertia groups over the places prime to `ν` of norm at most that of `P`, each `g` has an `h ∈ H` with `g h ∈ U ∩ ker χ`. {lean New.GaloisRep.exists_mul_mem_ker_symmetrise_inf_ker}
- Split places: a place of `ℚ(√−D)` that contains `(D + 1)/4` is split and prime to `D`. {lean New.GaloisRep.IsSplitPrimeToDisc.of_mem}
- The objects of the statement: the step field `E′` of `χ` is the fixed field of the kernel `U` of `g ↦ χ(g) + χ(gᶜ)`; a quadratic step for `ν` is the six conditions (i), (ii), (iii) and the three parts of (iv). {lean New.QZChar.stepField} {lean New.QZChar.symmetrise} {lean New.GaloisRep.IsQuadraticStep} {lean New.HasQuadSubfield}

## Proof
1. Take `i` in the integers of `E` with `i² = −1`; then `i ≠ 0`. The plan: `χ` is the quadratic character of `η`, where `η² = α τ`, `α ᾱ = D` and `τ` is real, so that `E′ = E(√−D)`. {lean lines 468-474}
2. Let `s` be the norm of the ideal `(4)`, so that no `w^s` contains `4`. {lean lines 475-477}
3. The norm lemma for `R = 4ν(2ν)^s` gives `D`, `α` with `α ᾱ = D`, and `P` prime to `ν` with `−D` a uniformiser there. As `R ∣ D + 1`: `D ≡ 3` mod `4`, `ν ∣ (D + 1)/4`, `w^s ∣ D + 1` for all `w ∣ 2ν`, and the real twist lemma (`s ≥ 1` as `4 ≠ 0`) gives `τ`. {lean lines 478-487}
4. Take `η ∈ Ω` with `η² = α τ`; then `η̄² = ᾱ τ`, and `y = (i/τ) η η̄` has `y² = −D`. Hence `y ≠ 0` and `η ≠ 0`. {lean lines 488-497}
5. Let `χ` be the quadratic character of `η`: `χ(g)` is `0` if `g η = η` and `1/2` if `g η = −η`. So every `g` fixing `η` lies in `ker χ`. {lean lines 498-500}
6. By symmetrising, `χ(g) + χ(gᶜ) = 0` exactly when `g` fixes `y`: so `U` is the subgroup fixing `y`. {lean lines 501-504}
7. At a place `A` of `Ω` over `w ∣ 2ν`, `1 − (−D) · 1² = D + 1` lies in `w^s`, so by the local test the decomposition group at `A` fixes `y` and lies in `U`. {lean lines 505-509}
8. As `−D` is a uniformiser at `P`, some `σ` in the inertia group over `P` sends `y` to `−y ≠ y`, so `σ ∉ U`. {lean lines 510-513}
9. So `2χ = 0`, `U` is not everything, and the inertia groups above `2` lie in `U` by step 7. With `p = 2`, `E′` and the idele character of `χ` form a step over `E`: clause (i). {lean lines 514-518}
10. As `U` fixes `y`, `y` is a square root of `−D` in `E′`, which therefore contains `ℚ(√−D)`. Clause (iv) for decomposition groups is step 7. {lean lines 519-532}
11. Clause (ii) is the generation lemma for `σ` of step 8, with `L` the norm of `P`. Clause (iii): a place of `E′` over `ν` contains `ν`, hence `(D + 1)/4`, so its place below in `ℚ(√−D)` is split and prime to `D`. {lean lines 533-536}
12. The rest of (iv): over `w ∣ ν`, the inertia group, and the decomposition group if `w` is split, fix `η` by the real twist, so lie in `ker χ`, and in `U` by step 7. {lean lines 537-540}

## About this proof
The quadratic step is cut out by a square root of `−D`. The norm `D = α ᾱ` is chosen with `D + 1` highly divisible at the places over `2ν` and with `−D` a uniformiser at one place `P` prime to `ν`. The character `χ` is that of `E(η)`, with `η² = α τ`, and `U` fixes exactly `y = (i/τ) η η̄`, a square root of `−D`. Then `D + 1` puts the decomposition groups at the places over `2ν` in `U`, the uniformiser at `P` makes `P` ramify, which gives the generation, and the real twist `τ` controls `η` at the places over `ν`. Its user is the quadratic steps lemma with the fields written out (`exists_isStep_hasQuadSubfield`).

## Not opened
- The proofs of the norm, real twist and generation lemmas.
- The definitions of the idele character, the decomposition and inertia groups, and steps, beyond the words above.
