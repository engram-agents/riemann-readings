## What this proof uses
- Standing assumptions: a CM field `E` with a primitive root of unity of order 5040; admissible filling data `S` of shape `𝔰` over `E`, with `ϱ` hyperbolic planes, level `M` and size parameter `b`; a class `c`. {lean New.Filling.isBoxPartitionOfUnity_reducedIndicator}
- Residue domains (4.4.49): a set `D` of tuples of complex numbers, one per infinite place, is one if it is measurable, its points have modulus at most `b^26` at every place, and every tuple has exactly one translate in `D` by `M` times an integer of `E`. {lean New.Filling.IsResidueDomain} {lean New.Filling.levelMultiples}
- Reduced points (4.4.51, 4.4.52): a point `y = (y_v)` of `G_∞`, one element per infinite place, is reduced for `D` if for every `i < j` the entry `(i, j)` of the triangular matrices of the `y_v`, read in the rational frame, is a tuple in `D`. The reduced indicator `ω` is the indicator of the points reduced for a residue domain chosen once by Hilbert's choice operator. {lean New.Filling.reducedPoints} {lean New.Filling.ratTriangle} {lean New.Filling.reducedIndicator}
- Partitions of unity in boxes (4.4.53): for `c`, a function `ω ≥ 0` on `G_∞` is one if it is measurable, at most 1, left invariant under the fixer of the frame at each place, zero unless each `y_v` has frame vectors of norm at most `b^27` times its Bessel length, and `Σ_γ w(γ) ω(γ y) = 1` over `γ ∈ 𝖴_c(M)` for every weight `w` on `𝖴_c(M)` with sum one over each right coset of `𝖴⁰_c(M)`. {lean New.Filling.IsBoxPartitionOfUnity}
- The groups: `𝖴_c(M)` is the group of rational unipotent `u` with `h_c⁻¹ u h_c` in the principal level, and `𝖴⁰_c(M)` its subgroup fixing every frame vector. {lean New.Filling.classUnipotent} {lean New.Filling.classUnipotent₀}
- Residue domains exist (4.5.34): under the standing assumptions some `D` is a residue domain. {lean New.Filling.exists_isResidueDomain}
- Reduced points give a partition (4.4.294): for every residue domain `D` and every class `c`, the indicator of the points reduced for `D` is a partition of unity in boxes for `c`. {lean New.Filling.IsResidueDomain.isBoxPartitionOfUnity}

## Proof
1. Since residue domains exist (4.5.34), the domain chosen by Hilbert's operator is one; 4.4.294 for that domain and `c` says its reduced indicator, which is `ω`, is a partition of unity in boxes. {lean lines 89-89}

## About this proof
The reduced indicator is defined through a choice: Hilbert's operator picks a residue domain if there is one, and an arbitrary set otherwise. This lemma removes the "if": existence (4.5.34) makes the pick a residue domain, and then the general theorem (4.4.294) applies to it. Nothing depends on which residue domain was picked.

## Not opened
- The construction of a residue domain (4.5.34) and the partition property for every residue domain (4.4.294); both are cited.
