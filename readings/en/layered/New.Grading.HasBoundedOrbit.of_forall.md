## What this proof uses
- Standing assumptions: a grading `Y` that presents a hermitian space `V` over a CM field that contains a primitive root of unity of order 5040, as a definite part plus a string of graded vectors; a finite adele `q`, a natural number `i` and a point `g` of the finite adelic unitary group of `V`. {lean New.Grading.HasBoundedOrbit.of_forall} {lean New.Gf}
- Groups: `Y.unipotent` is the group of adelic points whose matrix in rational coordinates, minus `1`, strictly raises grades; `Y.besselGroup`, the Bessel subgroup, of those whose matrix sends each string vector of grade `≥ 0` to itself plus string vectors of higher grade; the finite Bessel subgroup, of the finite `h` with `(1, h)` in it. {lean New.Grading.unipotent} {lean New.Grading.besselFin} {lean New.G}
- Lattices: a lattice is graded when it contains the part in each grade of each of its vectors; `Λ(g)` is the lattice of `g`. {lean New.Grading.IsGraded} {lean New.Space.lattice}
- Bounds: `g` has the bounds for `q` and `i` when `q̄^i Λ⁻(1) ⊆ Λ⁻(g)` and `q^i Λ⁻(g) ⊆ Λ⁻(1)`, `q̄` the conjugate of `q`, `1` the identity point and `Λ⁻` the intersection of a lattice with the span of the string. {lean New.Grading.HasLatticeBounds}
- Bounded orbits: the orbit of `g` is bounded for `q` and `i` when some `h` in the finite Bessel subgroup makes `Λ(h g)` graded and `h g` have the bounds. {lean New.Grading.HasBoundedOrbit}
- Iwasawa decomposition for the flag of the grades: for every `g` there is a finite point `u` with `(1, u)` in `Y.unipotent` and `Λ(u g)` graded. {lean New.Grading.exists_isGraded}
- The unipotent subgroup lies in the Bessel subgroup. {lean New.Grading.unipotent_le_besselGroup}

## Proof
1. By the Iwasawa decomposition, take `u` with `(1, u)` in `Y.unipotent` and `Λ(u g)` graded. {lean lines 242-244}
2. As the unipotent subgroup lies in the Bessel subgroup, `u` is in the finite Bessel subgroup. {lean lines 245-245}
3. The hypothesis gives the bounds for `u g`, so `u` witnesses the bounded orbit. {lean lines 246-246}

## About this proof
A bounded orbit asks for one translate by the finite Bessel subgroup that is both graded and bounded. This lemma (3.3.98) reduces it to the bounds alone: if every graded translate has the bounds, it suffices that some translate is graded, and the Iwasawa decomposition gives one already in the unipotent subgroup. Its users are the bounds from a nonzero unfolding stage (3.3.367) and the integral over the lower chain (3.3.404).

## Not opened
- The proof of the Iwasawa decomposition and of the inclusion of the unipotent subgroup in the Bessel subgroup.
- The definitions of the grading, the rational coordinates and the lattice of a point, beyond the words above.
