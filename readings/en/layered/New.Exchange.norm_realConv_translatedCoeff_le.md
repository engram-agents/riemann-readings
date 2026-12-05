## What this proof uses
- Standing assumptions: data `D` with the field `E`, `f = D.f` infinite places and `M = D.M`; a hermitian space `V` over `E` with basis indices `ι`, of rank `|ι|`, and signs `s`; `V ⊕ ⟨1⟩`, the orthogonal sum of `V` and a line of sign `+1`; for a real point `ω`, `(ω, 1)` is the point equal to `ω` at the infinite places and `1` at the finite ones. {lean New.Exchange.norm_realConv_translatedCoeff_le} {lean New.Space.sum} {lean New.signedSpace}
- Sizes (`HasDeepLevelSizes`): for naturals `A`, `L`, `ϰ` and reals `Δ`, `𝔯`: `8 (|ι| + 1)² < A`, `ϰ < A`, `2 f (|ι| + 1) + 2 ≤ A`, `M` times the square of the cusp constant at most `Δ`, `2000 (|ι| + L + 1)⁶ ≤ Δ`, `f ≤ Δ`, `Δ^(20 A (f + 1)) ≤ 𝔯`, and `𝔯^(3|ι| + 2) ≤ |Φ_w(𝔟)|` at every `w`, `Φ_w` the embedding at `w`. {lean New.Exchange.HasDeepLevelSizes}
- From the sizes: the bound `2000 (|ι| + L + 1)⁶ ≤ Δ` alone gives `16 ≤ Δ`, and then, with `ϰ < A` and `Δ^(20 A (f + 1)) ≤ 𝔯`, `Δ ≤ 𝔯`. {lean New.Exchange.HasDeepLevelSizes.sixteen_le} {lean New.Exchange.HasDeepLevelSizes.beta_le_m}
- Levels: the deep level is the principal level of `𝔟 = D.gridLevelGen`, on `V` and on `V ⊕ ⟨1⟩`; a function has a level if right translation by each element of the level fixes it; a level has positive volume. {lean New.principalLevel} {lean New.Data.gridLevelGen} {lean New.HasLevel} {lean New.measureReal_pos_of_isLevel}
- Gaps: a large gap of `l'_w` for `2A` is the gap `500 (|ι| + 1)³ + 2A`: distinct entries of the parity of `|ι|`, apart by at least twice that where the signs differ. {lean New.HCParam.HasLargeGap} {lean New.HCParam.HasGap}
- The translated coefficient: for real points `α`, `ω` of `U(V ⊕ ⟨1⟩)`, `c(g) = ∏_w conj(𝔪_w(α_w⁻¹ g_w ω_w))`, with `𝔪_w` the matrix coefficient of `l'_w`; its slice is `ψ(ζ) = c(ζ ⊕ 1)` on the real points of `U(V)`. {lean New.Exchange.translatedCoeff} {lean New.HCParam.dsCoeff}
- The slice constant: `𝒞 = ∏_w [(2 (‖α_w‖ ‖ω_w‖)²)^A 16^A v]`, with `v` the volume of the unit ball around `1` in `U(V)` at one place. {lean New.Exchange.sliceConst}
- Right convolution over the real points: `(ψ ∗ y)(z) = ∫ ψ(ζ) y(z ζ) dζ`. {lean New.realConv}
- The first minimum `λ(z)` at an adelic point `z`: the least length of a nonzero vector of the lattice of `V` moved by `z`, cut off at `1`. {lean New.Space.firstMinimum} {lean New.Space.move}
- The period is zero (`poincare_period_translatedCoeff_eq_zero`): if `y` is Petersson orthogonal to `𝔤 ↦ φ((𝔤 ⊕ 1)(ω, 1))`, a product in the group, for all forms `φ` on `V ⊕ ⟨1⟩` of type `l'` and level `K`, with `8 (|ι| + 1)² < A` and large gaps for `2A`, then the Poincaré series of `c` at level `K`, centred at `z ⊕ 1`, has period `0` against `y`. {lean New.Exchange.poincare_period_translatedCoeff_eq_zero} {lean New.Exchange.poincareKernel} {lean New.Space.petersson}
- Unfolding (`norm_poincare_period_sub_le`), hypotheses: `E` has a primitive root of unity of order `5040`; `F` is automorphic on `V`, bounded by `S`, of the principal level of `𝔞 ≠ 0`; `|Φ_w(𝔞)| ≥ R ≥ 0` at every `w`; `𝔡² ≤ R λ(z)`, `10 ≤ 𝔡` and `f ≤ 𝔡`; `2 f (|ι| + 1) + 2 ≤ A` and `8 (|ι| + 1)² < A`; and large gaps for `2A`. {lean New.Exchange.norm_poincare_period_sub_le}
- Unfolding, conclusion: the slice is integrable, and the period against `F` of the Poincaré series of `c` at the principal level of `𝔞`, centred at `z ⊕ 1`, differs from `vol(level) (ψ ∗ F)(z)` by at most `vol(level) 𝒞 S (10/𝔡)`. {lean New.Exchange.norm_poincare_period_sub_le}

## Proof
1. The sizes give `16 ≤ Δ ≤ 𝔯`. Let `μ` be the volume of the deep level of `V` and `ψ` the slice. {lean lines 428-430}
2. By orthogonality the period of the Poincaré series of `c` at the deep level, centred at `z ⊕ 1`, is `0`. {lean lines 431-433}
3. Unfolding with `F = y`, `𝔞 = 𝔟` (nonzero by an instance), `R = 𝔯^(3|ι| + 2)` (the last size bound) and `𝔡 = 𝔯` (`f ≤ Δ ≤ 𝔯` and `10 ≤ 16 ≤ 𝔯` by step 1) makes `ψ` integrable and gives `|0 − μ (ψ ∗ y)(z)| ≤ μ 𝒞 S (10/𝔯)`. {lean lines 434-437}
4. As `μ > 0`, dividing by `μ` gives the bound. {lean lines 438-439}

## About this proof
This is the step "the smoothing of `y` is small" in the vanishing criterion away from the cusp. By the zero period, the orthogonality of `y` makes the period of the Poincaré series of the translated coefficient for `l'` `0`. Unfolding writes that period as the volume of the deep level times the convolution of `y` with the slice, up to an error of `10/𝔯` relative to `𝒞 S`; with the main term all that is left, the convolution itself is at most `𝒞 S (10/𝔯)`. The hypothesis `𝔯² ≤ 𝔯^(3|ι| + 2) λ(z)` is the unfolding's separation condition with `𝔡 = 𝔯`. Its user is the bound away from the cusp (`norm_le_half_of_le_firstMinimum`), which averages the convolution for `α = ω`, translated by `(ζ, 1)`, over the kernel of `y`, and rewrites each translate as the convolution at `z` for `α = (ζ ⊕ 1) ω`, which this lemma bounds.

## Not opened
- The proofs of the zero period and of unfolding.
- The definitions of Poincaré series, matrix coefficients, the Petersson product, levels, the first minimum and the measures, beyond the words above.
