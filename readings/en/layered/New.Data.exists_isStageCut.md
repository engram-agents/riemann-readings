## What this proof uses
- Standing assumptions: the data `D` with its CM field `E` and `ϱ`; for `j ≤ 2ϱ + 1` the hermitian space `Y_j` and `G_j` the finite adelic points of its unitary group; a tame character `ϑ` with its finite set `Q` of places, and `q` the product of the norms of the places of `Q`. {lean New.Data.exists_isStageCut} {lean New.Data.TameChar} {lean New.Data.TameChar.normQ} {lean New.Gf}
- Conjugates: the conjugate of a place `w` of `E`, and the conjugate `𝔞̄` of a finite adele `𝔞`, are their images under the complex conjugation of `E`. {lean New.Grading.HasLatticeBounds}
- Levels (3.2.491): `J°` is the stabiliser of the standard lattice, a compact group of points integral at every place (in `GL(𝒪_w)` at the place `w`), and the level of `ϑ` on `Y_j` is its subgroup of elements that reduce to `1` at the chosen places (the prime divisors of a fixed integer of `E` given by the data) and at the places of `Q`. {lean New.stdLevel} {lean New.isCompact_stdLevel} {lean New.Data.levelY} {lean New.levelOf_le_stdLevel} {lean New.stdLevel_le_localLevel} {lean New.localLevel} {lean New.localIntGL}
- A level is an open subgroup of `J°`; both `J°` and the level of `ϑ` are levels. {lean New.IsLevel} {lean New.instIsLevelLevelOf}
- The finite Bessel subgroup `R_j` of the grading of `Y_j`. {lean New.Data.gradingY} {lean New.Grading.besselFin}
- Cover multiplicity (3.3.1): for a finite set `Ω` of classes of `G_j` modulo the level of `ϑ`, `μ(g)` is the number of classes of `ρ ∈ R_j` modulo `R_j ∩ J°` with `ρ⁻¹ g` in a class of `Ω`, and `0` if there are infinitely many. {lean New.Seesaw.coverMultiplicity}
- The twist idele (3.3.360, 3.3.361): an invertible finite adele `𝔱` with the valuation of a uniformiser at the places of `Q` and a unit at all other places. {lean New.Data.twistIdele} {lean New.Data.valued_twistIdele}
- Bounded orbits: the orbit of `g` under `R_j` is bounded for `𝔱` and `j` when some `ρ g`, `ρ ∈ R_j`, has a graded lattice `Λ′` (one containing the part in each grade of each of its vectors) with `𝔱̄^j Λ⁻ ⊆ Λ′⁻` and `𝔱^j Λ′⁻ ⊆ Λ⁻`, `Λ` the lattice of `1` and `⁻` the intersection with the span of the string. {lean New.Grading.HasBoundedOrbit} {lean New.Grading.HasLatticeBounds} {lean New.Grading.IsGraded} {lean New.Grading.latticeMinus}
- Stage cuts (3.3.370): `Ω` is a stage cut when `R_j ∩ J°` permutes `Ω`; every `g` with class in `Ω` is integral at each place not dividing `q`; at each such `g`, `μ(g)` divides a power of `q`; and `μ(g) ≠ 0` at every `g` whose orbit is bounded for `𝔱` and `j`. {lean New.Data.IsStageCut}
- The conclusion (3.3.371): for every `j ≤ 2ϱ + 1` some finite set `Ω` of classes of `G_j` modulo the level of `ϑ` is a stage cut. {lean New.Data.exists_isStageCut}
- Finitely many representatives: let `E` have a primitive root of unity of order 5040, and let an invertible finite adele have valuation `1` outside a set `Q` of places. Then for each exponent some finite set `C` of points, each with component `1` outside `Q` and its conjugates, meets every orbit bounded for that adele and exponent, up to `J°`: `ρ g ∈ C J°` for some `ρ ∈ R_j`. {lean New.Grading.exists_finite_representatives} {lean New.Gf.supportedOn} {lean New.HasPrimitiveRoot5040}
- Conjugate powers (3.3.369): if `g` is in `GL(𝒪_w)` at every place `w` outside `Q` and its conjugates, some `ℓ` has `(g u g⁻¹)^{q^ℓ} ∈ J°` for all `u` in the level of `ϑ` on `Y_j`. {lean New.Data.exists_conj_pow_mem_stdLevel}
- A place of `Q`, or the conjugate of one, divides `q`. {lean New.Data.normQ_mem_and_notMem_of_mem_Q}
- Cuts in general (3.3.7), the data: subgroups `S` and `J ≤ A ≤ B` of the finite adelic unitary group, `J` and `A` levels, and a whole number `𝔟`; a compact set `𝒦` whose points `g` lie in `B` and have an `ℓ` with `(g u g⁻¹)^{𝔟^ℓ} ∈ A` for all `u ∈ J`; and a property `W` such that `W g` gives `ρ ∈ S` with `ρ g ∈ 𝒦`. {lean New.Seesaw.exists_finset_coverMultiplicity_dvd_pow}
- Cuts in general, the result: some finite set of cosets of `J` is stable under `S ∩ A` and has its points in `B`, and wherever `g` has its class in the set or `W g` holds, the multiplicity divides a power of `𝔟`. {lean New.Seesaw.exists_finset_coverMultiplicity_dvd_pow}

## Proof
1. As `𝔱` is a unit outside `Q`, and `E` has a primitive root of unity of order 5040 by construction, some finite set `C` of points with component `1` outside `Q` and its conjugates has `ρ g ∈ C J°`, `ρ ∈ R_j`, for every `g` whose orbit is bounded for `𝔱` and `j`. {lean lines 104-106}
2. Every point of `C J°` is in `GL(𝒪_w)` at each place `w` outside `Q` and its conjugates. {lean lines 107-111}
3. So every point of `C J°` is integral at each place not dividing `q`, since such a place is outside `Q` and its conjugates. {lean lines 112-114}
4. Cuts in general apply with `S = R_j`, `J` the level of `ϑ`, `A = J°`, `B` the points integral at the places not dividing `q`, `𝔟 = q` and `𝒦 = C J°`, compact as `C` is finite; `J` and `J°` are levels and `J ≤ J° ≤ B`, by the levels line. {lean lines 116-118}
5. The points of `𝒦` lie in `B` by step 3 and meet the power condition by conjugate powers and step 2; with `W` the bounded orbits, step 1 is the orbit condition. This gives a finite set `Ω`. {lean lines 119-119}
6. `Ω` has the first three properties of a stage cut. At `g` with a bounded orbit, `μ(g)` divides `q^ℓ` for some `ℓ`, and `q ≠ 0` as each norm is nonzero, so `μ(g) ≠ 0`. {lean lines 120-122}

## About this proof
The cut comes from the general statement on cuts. The work here is to supply its compact set: finitely many representatives of the bounded orbits, times `J°`. Their points are integral outside `Q` and its conjugates, and that gives both the integrality at the places not dividing `q` and, through conjugate powers, the power condition. The last property of a stage cut then needs no new argument: a number that divides a power of `q`, which is not zero, is not zero.

## Not opened
- The proofs of finitely many representatives, of cuts in general and of conjugate powers.
- The gradings, the Bessel subgroup, the lattices, the tame character and the twist idele, beyond the words above.
