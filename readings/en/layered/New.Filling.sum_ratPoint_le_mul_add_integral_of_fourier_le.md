## What this proof uses
- Standing assumptions: a filling `S` of shape `𝔰` over a CM field `E`; `ϖ` the generator of the different of `E`; `Φ_v` the chosen complex embedding at the infinite place `v`; a finite set `T` of finite places; `E_∞ × E_T` the product of the infinite places, read in `ℂ`, and of the completions at `T`. {lean New.Filling.sum_ratPoint_le_mul_add_integral_of_fourier_le} {lean New.LocProd}
- The generator is nonzero (4.4.19): `ϖ ≠ 0`. {lean New.Filling.deltaE_ne_zero}
- Points (4.6.56): for scales `l_v` and `t ∈ E`, the point of `t` has components `l_v Φ_v t` at the infinite places and the image of `t` at `T`; with the scales `u_v` it is written `t_u`. {lean New.Filling.ratPoint}
- Integral off `T`: integral at every finite place outside `T`. {lean New.Filling.ratIntegralOff}
- The character (4.6.53): `ψ` on `E_∞ × E_T` is the product of `c ↦ exp(c − c̄)` at the infinite places and of the self-dual character at `T`; the transform of `f` is `f̂(ξ) = ∫ ψ(ξ z) f(z) dz`. {lean New.Filling.globalChar} {lean New.wave}
- Volumes: with Lebesgue measure at the infinite places of the totally complex `E`, `vol(Ô)` is the volume of the integral finite adeles for which the adeles modulo `E` have mass one. {lean New.volÔ}
- The extension (4.6.65): `f̃` on the adeles `𝔸` reads `f` after scaling by `u_v` at the infinite places and projecting to `T`, on the adeles integral off `T`, and is zero elsewhere. {lean New.Filling.extendToAdeles} {lean New.𝔸}
- Values and invariance (4.6.68, 4.6.69): at the diagonal image of `y` integral off `T`, `f̃` is `f(y_u)`; and `f̃` is invariant under the integral finite adeles that vanish at `T`. {lean New.Filling.extendToAdeles_toAdele} {lean New.Filling.extendToAdeles_sub_adeleOfLocal_add} {lean New.toAdele}
- Regularity (4.6.70, 4.6.71): for `u_v > 0` and `f` integrable, `f̃` is integrable; if `f` is lower semicontinuous at `y_u`, `y` integral off `T`, so is `f̃` at the diagonal image of `y`. {lean New.Filling.integrable_extendToAdeles} {lean New.Filling.lowerSemicontinuousAt_extendToAdeles}
- Support of a transform (4.6.64): if a function on the adeles is invariant under the integral finite adeles that vanish at `T`, and its transform at `y/ϖ` is not zero, then `y` is integral off `T`. {lean New.Filling.mem_ratIntegralOff_of_transform_ne_zero}
- The transform at `T`-integers (4.6.72): for `u_v > 0`, `f` integrable and `y` integral off `T`, the transform of `f̃` at `y/ϖ` is `vol(Ô)/∏_v u_v²` times `f̂(ξ_y)`, `ξ_y` the point of `y` with the scales `2π√−1/(Φ_v ϖ u_v)`. {lean New.Filling.integral_stdAddChar_mul_extendToAdeles}
- One-sided Poisson summation: on the adeles of a totally complex field, with the standard character `ψ_𝔸` and `E` of covolume one, let `F ≥ 0` be integrable and lower semicontinuous at finitely many rational points. {lean New.IsDualFamily.sum_le_of_fourier} {lean New.stdAddChar} {lean New.ratAdeles}
- Poisson summation, the conclusion: if `B` bounds the sum of `|∫ ψ_𝔸(−ζ x) F(x) dx|` over the `ζ` of each finite subset of `E`, then the sum of `F` over the points is at most `B`. {lean New.IsDualFamily.sum_le_of_fourier}

## Proof
1. Put `c = vol(Ô)/∏_v u_v²`, extend `f` to `f̃` (4.6.65), and for `y ∈ E` let `ξ_y` be the point of `y` with the scales `2π√−1/(Φ_v ϖ u_v)`. {lean lines 430-439}
2. If the transform of `f̃` at `y/ϖ` is not zero, then `y` is integral off `T`, by the support of a transform, as `f̃` is invariant (4.6.69). {lean lines 440-443}
3. For `y` integral off `T`, the transform of `f̃` at `y/ϖ` has modulus `c |f̂(ξ_y)|` (4.6.72), as `c ≥ 0`. {lean lines 444-447}
4. `|f̂(ξ_0)| = ∫ f`, as `ξ_0 = 0` and `f ≥ 0`; and `ξ_y` is invertible for `y ≠ 0`, as `u_v > 0` and `ϖ ≠ 0`. {lean lines 448-451}
5. For each finite set of `y ∈ E`, the moduli of the transforms of `f̃` at `y/ϖ` sum to at most `c (ε s + ∫ f)`. {lean lines 452-467}
   1. By steps 2 and 3 the sum is that of `c |f̂(ξ_y)|` over those `y` integral off `T`; adding `y = 0`, it is at most `c ∫ f` plus the sum over the nonzero ones, over which `Δ(ξ_y)` sums to at most `ε` by hypothesis. {lean lines 452-463}
   2. For those, `|f̂(ξ_y)| ≤ Δ(ξ_y) s` by step 4 and the bound on `f̂`; so the sum is at most `c (∫ f + ε s)`. {lean lines 464-467}
6. As `ϖ ≠ 0`, `y ↦ y/ϖ` is a bijection of `E`, so the bound of step 5 holds for the transforms of `f̃` at every finite set of frequencies. {lean lines 468-472}
7. The sum of `f(t_u)` over `V` is that of `f̃` at the diagonal images of `V` (4.6.68); `f̃` is nonnegative, and integrable and lower semicontinuous there (4.6.70, 4.6.71), so one-sided Poisson summation and step 6 bound it by `c (ε s + ∫ f)`. {lean lines 473-481}

## About this proof
This is Poisson summation on the adeles in one-sided form: for `f ≥ 0`, lower semicontinuous at the points, the sum over the points of `V` is bounded, not computed, by the moduli of the transform of the extension `f̃` over all frequencies. Since `f̃` is invariant under the integral finite adeles that vanish at `T`, only the frequencies `y/ϖ` with `y` integral off `T` contribute, each with `c |f̂(ξ_y)|`. The zero frequency gives the main term `c ∫ f`; the others give at most `c ε s` by the bound on `f̂`. Its user, 4.6.88, applies it to bound a density sum.

## Not opened
- The proofs of the support of a transform (4.6.64) and of the facts about the extension: its values, invariance, integrability, lower semicontinuity and its transform at `T`-integers (4.6.68 to 4.6.72).
- The proof of one-sided Poisson summation on the adeles.
