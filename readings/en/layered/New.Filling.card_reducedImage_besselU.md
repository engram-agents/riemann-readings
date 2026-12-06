## What this proof uses
- Standing assumptions: `S` is a filling of shape `𝔰` over a CM field `E`, with `ϱ` hyperbolic planes and a definite summand `X₀` of rank `k`; its level primes are `p₀`, `p₁`, its level is `M = p₀ p₁`, and for each `i ∈ {0, 1}` it has a set of chosen places `w` of norm `p_i`, with `f` places in each set, `f` the number of infinite places of `E`. {lean New.Filling.card_reducedImage_besselU} {lean New.Filling.unipotentOrder} {lean New.Core.numInfPlaces}
- Reductions (4.4.14): for a subgroup `A` of the finite adelic unitary group, `Ā` is the image of its integral points in the product, over the chosen places, of the groups of invertible matrices over the residue fields. {lean New.Filling.reducedImage} {lean New.Filling.ResidueGL}
- Block unitriangular matrices: for a level function on the indices, an invertible matrix is block unitriangular if it equals the identity at every entry `(u, v)` with the level of `v` at most that of `u`. Its free entries are the `(u, v)` with the level of `u` below that of `v`. {lean New.unitriangular}
- Counting (4.4.465): over a commutative ring with `q` elements, the number of block unitriangular matrices is `q` to the power of the number of free entries. {lean New.card_unitriangular}
- The reduced unipotent group (4.4.475): an element `s` of the product of the matrix groups lies in `Ū`, the reduction of the Bessel unipotent group `𝖴`, exactly when each component `s_{i,w}` is block unitriangular for the Bessel levels. {lean New.Filling.mem_reducedImage_besselU} {lean New.Shape.Form.besselU} {lean New.BesselIndex.level}
- Bessel levels (4.4.476): the Bessel levels cut the basis indices into blocks of sizes `1, …, 1, k + 1, 1, …, 1`, with `ϱ` ones on each side, so there are `ϱ (2k + 2ϱ + 1)` free entries. {lean New.Filling.card_freeEntry_besselIndex}
- Residue fields (4.4.422): the residue field at a chosen place `w` of index `i` has `p_i` elements. {lean New.Filling.card_resField_eq_levelPrime} {lean New.ResField}

## Proof
1. Let `δ = ϱ (2k + 2ϱ + 1)`; by 4.4.476 it is the number of free entries for the Bessel levels. {lean lines 343-343}
2. By 4.4.475, `s ↦ (s_{i,w})` is a bijection from `Ū` onto the product, over `i ∈ {0, 1}` and the chosen places `w` of index `i`, of the groups of block unitriangular matrices over the residue field at `w`. {lean lines 344-347}
3. So `|Ū| = M^(f δ)`, which is by definition the unipotent order. {lean lines 348-356}
   1. By step 2, `|Ū|` is the product of the orders of these groups. {lean lines 348-351}
   2. By 4.4.465, 4.4.476 and 4.4.422, the factor at a place `w` of index `i` is `p_i^δ`. {lean lines 352-353}
   3. Each set of chosen places has `f` elements, so the product is `(p₀ p₁)^(f δ) = M^(f δ)`. {lean lines 354-356}

## About this proof
The order of the reduced Bessel unipotent group is a count. Membership in `Ū` is block unitriangularity at each chosen place (4.4.475), so `Ū` is in bijection with a product of groups of block unitriangular matrices over residue fields. Each has `p_i^δ` elements, one free choice per entry above the block diagonal, and with `f` places for each level prime the orders multiply to `M^(f ϱ (2k + 2ϱ + 1))`. Its users are 4.4.498, the order of the reduced Bessel subgroup, and 4.4.808.

## Not opened
- The proofs of 4.4.475, 4.4.476 and 4.4.422.
- The definitions of the Bessel unipotent group, the Bessel levels and the reduction map, beyond the words above.
