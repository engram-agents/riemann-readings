## What this proof uses
- Standing assumptions: a CM field `E` with a chosen complex embedding at each infinite place and a primitive root of unity of order 5040; admissible filling data `S` of shape `𝔰` over `E`, with level `M` and size parameter `b`; a class `c`. {lean New.Filling.IsResidueDomain.isBoxPartitionOfUnity} {lean New.CMType} {lean New.Filling.IsAdmissible} {lean New.HasPrimitiveRoot5040}
- Residue domains (4.4.49): a set `D` of tuples of complex numbers, one per infinite place, is one if it is measurable, its points have modulus at most `b^26` at every place, and every tuple has exactly one translate in `D` by `M` times an integer of `E`. {lean New.Filling.IsResidueDomain}
- Reduced points (4.4.51): a point `y = (y_v)` of `G_∞`, one element per infinite place, is reduced for `D` if the entries above the diagonal of its rational triangular matrix lie in `D`; `ω` is the indicator of these points, with values in `[0, ∞]`. {lean New.Filling.reducedPoints} {lean New.Filling.ratTriangle}
- The groups (4.4.45, 4.4.46): `𝖴_c(M)` is the group of rational points `u` of the Bessel unipotent group with `h_c⁻¹ u h_c` in the level; `𝖴⁰_c(M)` is its subgroup fixing every frame vector; `γ` acts on `y` through its rescaled images at the infinite places. {lean New.Filling.classUnipotent} {lean New.Filling.classUnipotent₀} {lean New.Filling.ratToInf}
- Partitions of unity in boxes (4.4.53): for `c`, a function `ω` on `G_∞` with values in `[0, ∞]` is one if it is measurable, at most `1` and left invariant under the fixer of the frame, and for every point `y`: `ω(y) = 0` unless each `y_v` lies in the box of radius `b^27` times its Bessel length, and `Σ_γ w(γ) ω(γ y) = 1` for every such `w` below. {lean New.Filling.IsBoxPartitionOfUnity}
- Weights: `w` on `𝖴_c(M)`, with values in `[0, ∞]`, whose sum over each right coset of `𝖴⁰_c(M)` is `1`. {lean New.Filling.IsBoxPartitionOfUnity}
- Boxes (4.3.1, 4.3.3): `y_v` lies in the box of radius `ρ` if `y_v⁻¹` moves each frame vector to a vector of norm at most `ρ`; its Bessel length is the infimum of `‖s y_v‖ + 1` over the Bessel subgroup. {lean New.frameBox} {lean New.besselLength}
- Measurability (4.5.41): for a residue domain `D`, the points reduced for `D` form a measurable set. {lean New.Filling.IsResidueDomain.measurableSet_reducedPoints}
- Reduced points lie in boxes (4.5.44): if `D` is a residue domain and `y` is reduced for `D`, each `y_v` lies in the box of radius `b^27` times its Bessel length. {lean New.Filling.IsResidueDomain.mem_frameBox}
- One coset (4.4.293): for a residue domain `D`, a class `c` and a point `y`, the `γ ∈ 𝖴_c(M)` with `γ y` reduced for `D` form exactly one right coset of `𝖴⁰_c(M)`. {lean New.Filling.IsResidueDomain.exists_mul_mem_reducedPoints_iff_rightCoset}
- Invariance (4.5.35): if every `s_v` fixes each frame vector, `s y` is reduced for `D` if and only if `y` is. {lean New.Filling.mul_mem_reducedPoints_iff}

## Proof
1. The points reduced for `D` form a measurable set (4.5.41), so their indicator `ω` is measurable. {lean lines 640-640}
2. If `ω(y) ≠ 0` then `y` is reduced for `D`, so each `y_v` lies in the box of radius `b^27` times its Bessel length (4.5.44). {lean lines 641-641}
3. Fix `y` and a weight `w`. By 4.4.293 the `γ ∈ 𝖴_c(M)` with `γ y` reduced form one right coset `𝖴⁰_c(M) γ₀`, so `w(γ) ω(γ y)` is `0` for `γ` outside it. {lean lines 642-656}
4. On that coset `ω(γ y) = 1`, so `Σ_γ w(γ) ω(γ y)` is the sum of `w(u γ₀)` over `u ∈ 𝖴⁰_c(M)`, which is `1` as `w` is a weight. {lean lines 657-662}
5. `ω` is an indicator, so `ω ≤ 1`. {lean lines 663-663}
6. If every `s_v` fixes each frame vector, `s y` is reduced exactly when `y` is (4.5.35), so `ω(s y) = ω(y)`. {lean lines 664-666}

## About this proof
This shows that reduced points give a partition of unity in boxes. The one real input is 4.4.293: for each point, the translates that are reduced form exactly one right coset of `𝖴⁰_c(M)`, so a weight with sum one on each such coset sums to one against `ω`. The other properties come straight from `D`: measurability, the box bound from the modulus bound `b^26`, and invariance, since the fixer does not change the triangular matrix. Its user (4.4.297) applies it to the residue domain that Hilbert's choice operator picks.

## Not opened
- The proofs of the one-coset theorem, the measurability and box lemmas and the invariance lemma.
- The definitions of the rational triangular matrix, the frame, the Bessel subgroup and the Bessel unipotent group, beyond the words above.
