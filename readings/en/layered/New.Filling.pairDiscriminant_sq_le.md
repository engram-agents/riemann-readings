## What this proof uses
- Standing assumptions: a CM field `E` with a primitive 5040th root of unity and `f` infinite places; filling data `S` with level `M = S.M` and `ϱ` hyperbolic planes; classes `c`, `c′`, a reduction `s` with `S.Agrees s`, and rational terms `γ`, `γ′` over `c`, `s`, `c′` of cell ranks `j`, `j′ ≤ ϱ + 1`; a natural `h ≤ S.meetNorm s`. {lean New.Filling.pairDiscriminant_sq_le} {lean New.Filling.Agrees} {lean New.Filling.termsOver} {lean New.Filling.HasCellRank} {lean New.Filling.meetNorm}
- The common lattice (4.5.277-4.5.280): `L_γ` is the lattice of the term `γ`; `P(γ, γ′)` is the part of `L_γ` in `commonLink(γ, γ′)`, and the common lattice, with discriminant `disc(γ, γ′)`, is the part of `L_γ ∩ L_γ′` there; `commonLink(γ, γ′)` is the set of first entries in `X₀` of pairs orthogonal to `z` lying in both links. {lean New.Filling.termLattice} {lean New.Filling.commonPart} {lean New.Filling.pairLattice} {lean New.Filling.pairDiscriminant} {lean New.commonLink} {lean New.Filling.discriminant}
- Sizes: `θ(γ)` is the torsion index of `γ` moved by the representatives of `c`, `c′`; `disc P(γ, γ′)` is the discriminant of `P(γ, γ′)`; `𝗀*(γ) = S.levelGauge j c c′ γ`, and `𝗀*(γ′)` at `j′`; `c⁺ = S.linkCorank γ γ′`, the codimension of `link γ ∩ link γ′` in each link. {lean New.Filling.torsionIndex} {lean New.Filling.translateByClassReps} {lean New.Filling.levelGauge} {lean New.Filling.linkCorank}
- One side (4.5.569): under the standing assumptions, `disc(γ, γ′) ≤ disc P(γ, γ′) · θ(γ′)`. {lean New.Filling.isLatticeOfRank_and_pairDiscriminant_le}
- Positivity and symmetry (4.5.571, 4.5.573): under the standing assumptions `disc(γ, γ′) ≥ 1`, and always `disc(γ, γ′) = disc(γ′, γ)`. {lean New.Filling.one_le_pairDiscriminant} {lean New.Filling.pairDiscriminant_comm}
- Congruence and cut (4.5.560): under the standing assumptions, `θ(γ) disc P(γ, γ′) · θ(γ′) disc P(γ′, γ) · η² ≤ (2/M)^(2 c⁺ f) 𝗀*(γ) 𝗀*(γ′)`, where `η = h` if `c⁺ = 0` and `ϱ < j`, and `η = 1` otherwise. {lean New.Filling.torsionIndex_mul_discriminant_commonPart_le}

## Proof
1. One side gives `disc(γ, γ′) ≤ disc P(γ, γ′) · θ(γ′)`; applied to `γ′`, `γ` and turned round by symmetry, it gives `disc(γ, γ′) ≤ disc P(γ′, γ) · θ(γ)`. {lean lines 833-842}
2. Positivity gives `disc(γ, γ′) ≥ 0`. By congruence and cut it suffices to show `disc(γ, γ′)² ≤ θ(γ) disc P(γ, γ′) · θ(γ′) disc P(γ′, γ)` and multiply by `η² ≥ 0`. {lean lines 843-848}
3. Multiplying the two bounds of step 1, which is allowed as `disc(γ, γ′) ≥ 0`, gives this, as their product is that right side with the factors in another order. {lean lines 849-856}

## About this proof
Each term bounds the discriminant of the common lattice by that of its own part in the common link times the torsion index of the other term. In the product of the two bounds the torsion indices change places, which gives the left side of congruence and cut (4.5.560) without its factor `η²`; that lemma bounds it by `(2/M)^(2 c⁺ f)` times the two gauges, divided further by `η²` when the links agree and `γ` has the top rank. Its users are the near-pair bound (4.5.586), which takes `h = 1`, and the sum over pairs with equal links (4.5.598), which keeps the gain.

## Not opened
- The proofs of one side, positivity, symmetry and congruence and cut.
- The definitions of the terms, the links, the frame `X₀` and the vector `z`, the lattice `L_γ`, the torsion index and the gauges, beyond the words above.
