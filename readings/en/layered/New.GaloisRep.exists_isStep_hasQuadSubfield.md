## What this proof uses
- Quadratic steps: for a CM field `E` with a primitive 5040th root of unity and `n ≠ 0` there are a continuous `ℚ/ℤ`-valued character `χ` of `Gal(Ω/E)` and a natural number `D`, with `ℚ(√−D)` in the step field of `χ` and `D ≡ 3` modulo `4`, that form a quadratic step over `E` for `n`. {lean New.GaloisRep.exists_isQuadraticStep}
- Quadratic step (the structure): its six fields are clause (a) of the statement, the generation clause (b), the splitting clause (c), and the three inclusions of (d), each stated for the step field of `χ` and the kernels written out. {lean New.GaloisRep.IsQuadraticStep}
- The step field: the fixed field of the kernel of the symmetrised character `g ↦ χ(g) + χ(gᶜ)`, where `gᶜ` is the conjugate of `g` by complex conjugation. The idele character of `χ` is `exp(2πi χ ∘ Art)` on the finite ideles of `E`. {lean New.QZChar.stepField} {lean New.QZChar.symmetrise} {lean New.QZChar.ideleChar}
- Quadratic subfield: `D ≡ 3` modulo `4`, and `E′` is an algebra over `ℚ(√−D)`. {lean New.HasQuadSubfield}
- Steps: `E′` with a character `μ` of the finite ideles of `E` is a step over `E` exactly when `E` has a primitive 5040th root of unity, `E′` is CM, Galois of prime degree over `E` with an integer of trace `1`, and `μ` has open kernel, is trivial on `E^×`, and `μ(z z̄) = 1` exactly when `z` is a principal idele times the norm of a finite idele of `E′`. {lean New.IsStep}
- Inertia above a set of finite places of `E`: the union of the inertia groups at the places of `Ω` over the places in the set. {lean New.inertiaAbove}
- Split and prime to the discriminant: a place of `ℚ(√−D)` that contains `(1 + √−D)/2` minus some integer, and that element is coprime to its conjugate. {lean New.GaloisRep.IsSplitPrimeToDisc}
- Places: the norm of a finite place `w` is the size of its residue field, and `w` is split when `w̄ ≠ w`. {lean New.FinPlace.q} {lean New.FinPlace.IsSplit} {lean New.IsPlaceOver}

## Proof
1. Take `χ`, `D`, the quadratic subfield and the quadratic step for `n` given by the quadratic steps lemma. {lean lines 567-567}
2. With the step field and the two kernels unfolded, the six fields of the step are (a), (b), (c) and the three parts of (d), in that order. {lean lines 568-570}

## About this proof
This is the existence of a quadratic step with the fields of the structure written out, so that a user can take them apart without naming the structure; the proof only repackages. Clause (b) says that the inertia groups at the small places prime to `n`, together with `U ∩ ker χ`, generate `Gal(Ω/E)`, and (d) puts the decomposition groups over `n` in `U` and their inertia groups in `U ∩ ker χ`. Its users are spherical compatibility in odd rank, which uses the steps to reduce to the split case, and avatar compatibility for Hecke characters, which takes `n` to be the norm of `w` and uses (c) and the decomposition part of (d) to make the place of `E′` under a place of `Ω` over `w` split, with the norm of `w`.

## Not opened
- The construction of the quadratic step.
- The definitions of the Artin map and of the decomposition and inertia groups, beyond the words above.
