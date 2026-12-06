## What this proof uses
- Standing assumptions: `E` is a CM field containing a primitive root of unity of order `5040`; `V` a hermitian space over `E`, with Gram matrix `J` and finite frame `F` (so `Fᴴ J F = 1`); `Y` a grading presenting `V` as a definite part plus a string, which gives each basis index a grade; `g` a point of the finite adelic unitary group of `V`. {lean New.Grading.exists_isGraded} {lean New.Gf} {lean New.Space.xFin} {lean New.Space.gram_xFin}
- Degrees: a matrix raises grades by at least `δ` if its entry in a row of grade `p` and a column of grade `q` vanishes whenever `p < q + δ`; it does not lower grades if this holds for `δ = 0`. Its part of degree `0` keeps the entries whose row and column have equal grades and is `0` elsewhere. {lean New.HasDegreeGe} {lean New.degreeZeroPart}
- Degree rules: bounds add under products; on matrices that do not lower grades, taking the part of degree `0` is multiplicative, sends `1` to `1`, and leaves a remainder that raises grades by at least `1`; a part of degree `0` does not lower grades. {lean New.HasDegreeGe.mul} {lean New.degreeZeroPart_mul} {lean New.degreeZeroPart_one} {lean New.HasDegreeGe.sub_degreeZeroPart} {lean New.hasDegreeGe_degreeZeroPart}
- Unipotents and coordinates: `Y.unipotent` is the group of adelic points whose matrix in rational coordinates, minus `1`, raises grades by at least `1`; a finite point `γ` has matrix `F γ F⁻¹`, and `(1, γ)` has matrix `1` at the infinite places and `F γ F⁻¹` at the finite ones. {lean New.Grading.unipotent} {lean New.Grading.mem_unipotent} {lean New.Space.ratCoordMatrixFin} {lean New.Space.ratCoordMatrix_inr}
- Lattices: `Λ(g)` is the set of finite adelic vectors `y` with `(F g)⁻¹ y` integral, and is graded if it contains the part of each grade of each of its vectors; `F γ F⁻¹` carries `Λ(g)` onto `Λ(γ g)`; for `K ∈ GL(Ô)`, `K y` is integral if and only if `y` is. {lean New.Space.lattice} {lean New.Space.mem_lattice} {lean New.Grading.IsGraded} {lean New.Space.mulVec_mem_lattice_mul} {lean New.mulVec_mem_intVectors_iff}
- Gram matrices: `(P P′)ᴴ J (P P′) = P′ᴴ (Pᴴ J P) P′`; if `Pᴴ J P = J′` then `P⁻¹` carries `J′` back to `J`; the part of degree `0` of a matrix commutes with the projection to each grade. {lean New.gram_mul} {lean New.gram_inv_of_gram_eq} {lean New.Grading.degreeZeroPart_mulVec_gradeProj}
- Hermite form (`exists_basis_hasDegreeGe`): for an invertible finite adelic matrix `Z` there is a basis `B` of the `Ô`-lattice spanned by the columns of `Z` (so `Z⁻¹ B ∈ GL(Ô)`) such that neither `B` nor `B⁻¹` lowers grades. {lean New.Grading.exists_basis_hasDegreeGe}
- Gram correction (`exists_gram_mul_eq_gram_degreeZeroPart`): for such a basis `B` of `Λ(g)`, with `B₀` its part of degree `0`, there is `ν ∈ GL(Ô)` with `ν − 1` raising grades by at least `1` and `(B ν)ᴴ J (B ν) = B₀ᴴ J B₀`. {lean New.Grading.exists_gram_mul_eq_gram_degreeZeroPart}

## Proof
1. The Hermite form for `Z = F g` gives a basis `B` of `Λ(g)`, with `(F g)⁻¹ B ∈ GL(Ô)`, such that neither `B` nor `B⁻¹` lowers grades. {lean lines 284-286}
2. The Gram correction gives `ν ∈ GL(Ô)`, with `ν − 1` raising grades, such that `(B ν)ᴴ J (B ν) = B₀ᴴ J B₀`, where `B₀` is the part of degree `0` of `B`. {lean lines 287-290}
3. Let `C₀` be the part of degree `0` of `B⁻¹`. As taking parts of degree `0` is multiplicative on `B` and `B⁻¹`, `B₀ C₀ = 1`. {lean lines 291-294}
4. Put `v = B ν C₀`. Then `vᴴ J v = C₀ᴴ B₀ᴴ J B₀ C₀ = J`. {lean lines 295-297}
5. As `v − 1 = (B − B₀) C₀ + B (ν − 1) C₀`, it raises grades by at least `1`: `B − B₀` and `ν − 1` do, and `B`, `C₀` do not lower grades. {lean lines 298-307}
6. So `γ = F⁻¹ v F` is a finite point, with matrix `v` in rational coordinates: as `J = (F⁻¹)ᴴ F⁻¹`, `γᴴ γ = Fᴴ (vᴴ J v) F = Fᴴ J F = 1`. {lean lines 308-311}
7. The matrix of `(1, γ)` is `1` at the infinite places and `v` at the finite ones, so `(1, γ)` is in `Y.unipotent`. {lean lines 312-315}
8. A vector `y` lies in `Λ(γ⁻¹ g)` if and only if `v y ∈ Λ(g)`, that is, `(F g)⁻¹ B ν (C₀ y)` is integral. As `(F g)⁻¹ B ν ∈ GL(Ô)`, this holds if and only if `C₀ y` is integral. {lean lines 316-319}
9. Take `u = γ⁻¹`, so `(1, u)` is in `Y.unipotent`. For `y ∈ Λ(u g)`, `C₀ y` is integral by step 8, and by step 8 again it remains to show that `C₀` sends the part of `y` of each grade `j` to an integral vector. {lean lines 320-321}
10. As `C₀` is a part of degree `0`, that image is the part of grade `j` of the integral vector `C₀ y`, whose entries are entries of `C₀ y` or `0`, so it is integral. {lean lines 322-325}

## About this proof
This is the Iwasawa decomposition for the flag of the grades, over the finite adeles: the unipotent group moves any finite point to one whose lattice is graded. A basis `B` of `Λ(g)` that does not lower grades is first corrected by `ν` to have the Gram matrix of its part `B₀` of degree `0`; then `v = B ν B₀⁻¹` is an isometry with `v − 1` raising grades, and `v⁻¹` carries `Λ(g)` onto the span of the columns of `B₀`, which is graded because `B₀` keeps each grade. The root of unity of order `5040` is used only by the Gram correction. The user is `HasBoundedOrbit.of_forall` (3.3.98), which reduces a bounded orbit to the bounds on graded translates.

## Not opened
- The proofs of the Hermite form, the Gram correction and the other cited lemmas.
- The definitions of the grading, the finite frame, rational coordinates, `Ô` and `GL(Ô)`, beyond the words above.
