## What this proof uses
- Standing assumptions: a CM field `E` with a chosen complex embedding at each infinite place and a primitive root of unity of order 5040; admissible filling data `S` of shape `𝔰` over `E`, with `ϱ` hyperbolic planes, level `M` and size parameter `b`; a class `c`. {lean New.Filling.isBoxPartitionOfUnity_reducedIndicator} {lean New.CMType}
- Residue domains (4.4.49): a set `D` of tuples of complex numbers, one per infinite place, is one if it is measurable, its points have modulus at most `b^26` at every place, and every tuple has exactly one translate in `D` by `M` times an integer of `E`. {lean New.Filling.IsResidueDomain} {lean New.Filling.levelMultiples}
- Reduced points (4.3.24, 4.4.50, 4.4.51): a point `y = (y_v)` of `G_∞`, one element per infinite place, is reduced for `D` if for every `i < j` the entries `(i, j)` of the Gram–Schmidt triangular matrices of the `y_v`, read in the rational frame (each multiplied by the ratio of the scales of frame vectors `i` and `j`), form a tuple in `D`. {lean New.Filling.reducedPoints} {lean New.Filling.ratTriangle} {lean New.gramSchmidtMatrix}
- The reduced indicator (4.4.52): `ω` is the indicator of the points reduced for the set that Hilbert's choice operator picks from the residue domains: an arbitrary set if there were none, and a residue domain under the standing assumptions (4.5.34). {lean New.Filling.reducedIndicator}
- Partitions of unity in boxes (4.4.53): for `c`, a function `ω ≥ 0` on `G_∞` is one if it is measurable, at most 1, left invariant under the fixer of the frame at each place, and for every point `y`: `ω(y) = 0` unless each `y_v` lies in its box, and `Σ_γ w(γ) ω(γ y) = 1` over `γ ∈ 𝖴_c(M)` for every nonnegative weight `w` on `𝖴_c(M)` with sum one over each right coset of `𝖴⁰_c(M)`. {lean New.Filling.IsBoxPartitionOfUnity}
- Boxes and the action (4.3.1, 4.3.3, 4.4.38): `y_v` lies in its box if it moves the frame vectors to vectors of norm at most `b^27` times its Bessel length, the infimum of `‖s y_v‖ + 1` over the Bessel subgroup; `γ` acts on `y` through its image at the infinite places, rescaled to the frame. {lean New.besselLength} {lean New.frameBox} {lean New.Filling.ratToInf}
- The groups (4.4.42, 4.4.45, 4.4.46): `𝖴_c(M)` is the group of rational points `u` of the Bessel unipotent group `𝖴` of block upper unitriangular isometries with `h_c⁻¹ u h_c` in the principal level, where `h_c` is the finite adelic image of a chosen representative of `c`; `𝖴⁰_c(M)` is its subgroup fixing every frame vector. {lean New.Filling.classUnipotent} {lean New.Filling.classUnipotent₀} {lean New.Filling.classRep} {lean New.Shape.Form.besselU}
- Residue domains exist (4.5.34): under the standing assumptions some `D` is a residue domain. {lean New.Filling.exists_isResidueDomain}
- Reduced points give a partition (4.4.294): for every residue domain `D` and every class `c`, the indicator of the points reduced for `D` is a partition of unity in boxes for `c`. {lean New.Filling.IsResidueDomain.isBoxPartitionOfUnity}

## Proof
1. Since residue domains exist (4.5.34), the domain chosen by Hilbert's operator is one; 4.4.294 for that domain and `c` says its reduced indicator, which is `ω`, is a partition of unity in boxes. {lean lines 89-89}

## About this proof
The reduced indicator is defined through a choice: Hilbert's operator picks a residue domain if there is one, and an arbitrary set otherwise. This lemma removes the "if": existence (4.5.34) makes the pick a residue domain, and then the general theorem (4.4.294) applies to it. The conclusion holds whichever residue domain was picked, although `ω` itself depends on the pick.

## Not opened
- The construction of a residue domain (4.5.34) and the partition property for every residue domain (4.4.294); both are cited.
