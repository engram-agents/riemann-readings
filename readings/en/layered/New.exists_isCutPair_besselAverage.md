## What this proof uses
- Standing assumptions: a shape `𝔰` with signs `ε` and a unitary frame taking the form of `G₁` to the diagonal form with signs `ε`; a parameter `l = 2λ` for `ε`, with coefficient `c_l` in the frame and formal degree `deg`; `r` the size of the matrices of `G₁`, `n = ϱ + 1`; `rep` a unitary representation of `U(X₀)` on `ℂ^I`. {lean New.exists_isCutPair_besselAverage}
- Large gap (`HasLargeGap`): the entries of `l` are distinct and of the parity of `r − 1`, and entries of `λ = l/2` at coordinates of different signs `ε` differ by at least `500 r³ + A`. {lean New.HCParam.HasLargeGap}
- Bessel functions (`IsBesselFunction`): bounded measurable `Ξ : G₁ → ℂ^I` with `Ξ(u y) = ψ(u) Ξ(y)` for `u` in the Bessel unipotent group `𝖴` and `Ξ(h y) = rep(h) Ξ(y)` for `h` in `U(X₀)`; `‖·‖₂` is the norm of `L²(𝖴∖G₁)`. {lean New.IsBesselFunction} {lean New.besselQuotMeasure}
- The average (4.3.209, 4.3.275, 4.3.278): for `rep` continuous, `ζ` a unit vector and `l` of large gap, `W = besselAverage l rep g₀ ζ`, `W(y) = ∫_R c_l(g₀⁻¹ s y) π(s)⁻¹ ζ ds` over `R = 𝖴 ⋊ U(X₀)`, is a Bessel function and integrable on `𝖴∖G₁`. {lean New.DiscreteSeries.besselAverage} {lean New.DiscreteSeries.isBesselFunction_besselAverage} {lean New.DiscreteSeries.integrable_besselAverage}
- Reproduction (4.3.276): convolution with `e = deg · c_l`, `(Ξ ∗ e)(y) = ∫ e(g⁻¹) Ξ(y g) dg`, gives back `W`. {lean New.DiscreteSeries.convolve_besselAverage} {lean New.convolve}
- The kernel: for `l` of large gap, `deg · c_l`, carried by the frame, is an idempotent kernel; in particular it is integrable. {lean New.isIdempotentKernel_dsCoeffInFrame}
- Continuity: on a second countable locally compact unimodular group, for `Ξ` bounded and measurable with values in a Hilbert space and `e` integrable, `Ξ ∗ e` is continuous. {lean New.IsBoundedMeasurable.continuous_convolve}
- Square integrals: a bounded measurable function lies in `L^∞`; for `Ξ` integrable and essentially bounded, the lower integral of `‖Ξ‖²` is the integral of `‖Ξ‖²`, so it is finite. {lean New.IsBoundedMeasurable.memLp_top} {lean New.lintegral_enorm_sq}
- The ball (4.3.267): the ball whose volume is `besselBallVolume g₀` has nonzero measure. {lean New.DiscreteSeries.besselBallVolume_ne_zero}
- Scaling (4.3.288): a finite nonzero `q` can be scaled to any natural number by the square of a real number. {lean New.exists_enorm_sq_mul_eq}
- Multiples (4.3.287): a continuous Bessel function times a continuous bounded real function that is left invariant under the Bessel subgroup `besselS = 𝖴H` is a Bessel function. {lean New.IsBesselFunction.smul_of_invariant}
- The cut (4.3.293, 4.3.295, 4.3.299): `F♭ = besselCut b F` is `F` times a cutoff of the length with values in `[0, 1]`, equal to `1` up to `b^(6n+2)/2`; so `‖F♭(y)‖ ≤ ‖F(y)‖`, and `F♭` is a Bessel function when `F` is a continuous one. {lean New.besselCut} {lean New.enorm_besselCut_le} {lean New.IsBesselFunction.besselCut}
- Where the cut acts (4.3.297, 4.3.298): `F♭` vanishes where the length exceeds `b^(6n+2)` (`InCut`), and differs from `F` only where it exceeds `b^(6n+2)/2`. {lean New.inCut_of_besselCut_ne_zero} {lean New.lt_besselLength_of_besselCut_ne}
- The decay majorant (4.3.72, 4.3.302): under the sizes, for `F = c W` with `‖F‖₂² = |I|`, the pair `F`, `F♭` has a decay majorant: a left `𝖴H`-invariant `w ≤ C < ∞` with `‖F(y)‖`, `‖F♭(y)‖` times `max(1, length(y)/b^(6n))^(3r³f)` at most `w(y)` and `C ∫ w ≤ b^(400r²) |I|`. {lean New.IsDecayMajorant} {lean New.exists_isDecayMajorant_besselAverage}
- The cut is close (4.3.300): with such a majorant, `b ≥ 2`, `r ≥ 100` and `f ≠ 0`, `‖F♭ − F‖₂² ≤ b^(−2r³f) |I|`. {lean New.IsDecayMajorant.lintegral_sq_besselCut_sub_le}
- Cut pairs (`IsCutPair`): `F`, `F♭` are continuous Bessel functions; `F` is integrable on `𝖴∖G₁`; `‖F‖₂² = |I|`, `‖F♭‖₂² ≤ |I|`; `F♭` vanishes off `InCut`; `‖F♭ − F‖₂² ≤ b^(−2r³f) |I|`; `F♭ = F` where the length is at most `b^(6n+2)/2`; and they have a common decay majorant. {lean New.IsCutPair} {lean New.FullOrCut.select}

## Proof
1. Let `W` be the average and `e = deg · c_l`: `W` is a Bessel function (4.3.275), and `W ∗ e = W` (4.3.276). {lean lines 424-427}
2. `W` is continuous, as `W = W ∗ e` with `W` bounded and measurable and the idempotent kernel `e` integrable; and `W` is integrable on `𝖴∖G₁` (4.3.278). {lean lines 428-431}
3. `‖W‖₂² ≠ 0`: otherwise the hypothesis on the volume makes the ball volume `0`, which it is not (4.3.267). {lean lines 432-434}
4. `‖W‖₂²` is finite, as `W` is integrable and bounded; so there is a real `c` with `c² ‖W‖₂² = |I|` (4.3.288). {lean lines 435-437}
5. Let `F = c W`. It is a Bessel function as `W` is continuous (4.3.287, with the constant `c`), `‖F‖₂² = c² ‖W‖₂² = |I|`, and `F ∗ e = c (W ∗ e) = F`. {lean lines 438-447}
6. The sizes, the volume hypothesis and the normalisation of step 4 give a decay majorant `w ≤ C` of the pair `F`, `F♭` (4.3.302). {lean lines 448-451}
7. The cut pair, field by field. {lean lines 452-463}
   1. `F` is a Bessel function by step 5, and `F♭` is one by 4.3.299; `F = c W` is integrable on `𝖴∖G₁`. {lean lines 452-456}
   2. `‖F‖₂² = |I|` by step 5, and `‖F♭‖₂² ≤ ‖F‖₂²` as `‖F♭(y)‖ ≤ ‖F(y)‖` (4.3.295). {lean lines 457-459}
   3. `F♭` vanishes off `InCut` (4.3.297); `‖F♭ − F‖₂² ≤ b^(−2r³f) |I|` by the majorant (4.3.300), as `b ≥ 2` and `r ≥ 100`; and `F♭ = F` up to `b^(6n+2)/2` (4.3.298). {lean lines 460-462}
   4. The majorant of step 6 is the common decay majorant. {lean lines 463-463}

## About this proof
This makes the function of a Bessel system from the average `W` of the coefficient `c_l` at a point `g₀`. A real multiple normalises it to `‖F‖₂² = |I|`; the volume hypothesis is what keeps `W` nonzero in `L²`, so the multiple exists. The Bessel property, the reproduction by `deg · c_l` and integrability pass from `W` to `F`, and the cut inherits the Bessel property and its bounds from `F`. The one estimate is the decay majorant (4.3.302), which also makes the cut close to `F` (4.3.300). Its user, the Bessel system (4.3.329), applies it at the point `g₀` of the stationary point (4.3.263).

## Not opened
- The proofs of 4.3.267, 4.3.275, 4.3.276, 4.3.278, 4.3.287, 4.3.288, 4.3.295, 4.3.297 to 4.3.300 and 4.3.302, and of the idempotent kernel.
- The definitions of the average, the cut, the length and the ball volume, beyond the words above.
