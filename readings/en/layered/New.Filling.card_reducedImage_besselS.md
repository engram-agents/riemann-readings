## What this proof uses
- Standing assumptions: `S` is a filling of shape `𝔰` over a CM field `E`, on the space `V = (ϱ hyperbolic planes) ⊕ X₀ ⊕ E z` with `X₀` definite of rank `k`; its level `M` is the product of its two level primes, with chosen places above them. {lean New.Filling.card_reducedImage_besselS}
- Reductions (4.4.14): for a subgroup `A` of the finite adelic unitary group, `Ā` is the image of its integral points in the product, over the chosen places, of the groups of invertible matrices over the residue fields. {lean New.Filling.reducedImage}
- Bessel groups: `𝖴` is the Bessel unipotent group, `H` the fixer of the basis vectors outside `X₀`, and `R` the Bessel subgroup. {lean New.Shape.Form.besselU} {lean New.Shape.Form.besselH} {lean New.Shape.Form.besselS}
- Unipotent order (4.4.477): `|Ū| = M^(f ϱ (2k + 2ϱ + 1))`, with `f` the number of infinite places of `E`, `k` the dimension of `X₀` and `ϱ` the number of hyperbolic planes. {lean New.Filling.card_reducedImage_besselU} {lean New.Filling.unipotentOrder}
- Trivial intersection (4.4.495): `Ū` and `H̄` meet only in the identity. {lean New.Filling.disjoint_reducedImage_besselU_besselH}
- Products (4.4.496): an element of the matrix groups lies in `R̄` exactly when it is `u h` with `u ∈ Ū` and `h ∈ H̄`. {lean New.Filling.mem_reducedImage_besselS}

## Proof
1. Multiplication `(u, h) ↦ u h` maps `Ū × H̄` into `R̄`, by 4.4.496. {lean lines 616-618}
2. It is a bijection: it is injective because `Ū` and `H̄` meet only in the identity (4.4.495), since `u h = u′ h′` for another pair `(u′, h′)` gives `u′⁻¹ u = h′ h⁻¹`; and it is onto by 4.4.496. {lean lines 619-624}
3. So `|R̄| = |Ū| |H̄| = |H̄| M^(f ϱ (2k + 2ϱ + 1))` by 4.4.477. {lean lines 625-625}

## About this proof
The Bessel subgroup `R` is the product `𝖴 H` of its unipotent part and the fixer of the vectors outside `X₀`. Using that the same holds after reduction at the chosen places (4.4.496), with trivial intersection (4.4.495), this theorem gives the order of `R̄` as the product of the two orders; the unipotent order is explicit (4.4.477). Its users trade `|R̄|` for `|H̄| |Ū|`: in the comparison of the Siegel constant and the mass ratio (4.6.184), `|H̄| |Ū|²` becomes `|R̄| |Ū|`.

## Not opened
- The proofs of 4.4.477, 4.4.495 and 4.4.496.
- The definitions of the Bessel groups and of the reduction map, beyond the words above.
