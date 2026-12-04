## What this proof uses
- Standing assumptions: a shape `𝔰` with `n = ϱ + 1` frame vectors, `r` the size of the matrices of `G₁` and `X₀` its positive definite middle part; a finite index set `I` and a unitary representation `rep` of `U(X₀)` on `ℂ^I`; signs `ε`, a doubled Harish-Chandra parameter `l = 2λ` for them, naturals `A` and `L`, `F : G₁ → ℂ^I` and a real `B`. {lean New.IsBesselFunction.hasSchurBound_of_convolve_eq} {lean New.Shape.G₁}
- The hypotheses: `l` has gap `500 r³ + A` and entries of absolute value at most `L`; `F` is a Bessel function for `rep`, integrable over `𝖴 ∖ G₁`, with `F * (deg · c_λ) = F`; and `(r + 1)⁴ (L + r + 1 + 2 n²) ≤ B`. {lean New.HCParam.HasLargeGap} {lean New.besselQuotMeasure}
- The conclusion: `F` has the Schur bound for `rep` with constants `B` and `D = ‖F‖₂² / deg`, the norm taken over `𝖴 ∖ G₁`. {lean New.IsBesselFunction.hasSchurBound_of_convolve_eq}
- Discrete series: `c_λ` is the coefficient on `G₁` of the discrete series of `λ`, carried by the frame, and its formal degree `deg` is the reciprocal of `∫ |c_λ|²`. {lean New.HCParam.dsCoeffInFrame} {lean New.HCParam.formalDegree}
- Bessel functions: bounded measurable `V` with `V(u y) = ψ(u) V(y)` for `u` in the unipotent group `𝖴` and `V(h y) = rep(h) V(y)` for `h ∈ U(X₀)`. {lean New.IsBesselFunction}
- Convolution: `(V * K)(y) = ∫ K(g⁻¹) V(y g) dg`, and `φ̌(y) = φ(y⁻¹)`; the convolution of a Bessel function with an integrable kernel is again a Bessel function. {lean New.convolve} {lean New.IsBesselFunction.convolve_of_integrable}
- Schur bounds (4.3.67, 4.3.66): `F = V_∅` for continuous `V_w`, `w` a word in the matrix units `(p, q)`, all Bessel functions for `rep`, with `(V_w ∘ γ)′ = Σ_{p,q} Z_{pq} V_{(p,q) w}(γ)` along curves with `γ′ = γ Z`, and `∫_{𝖴∖G₁} |∫ φ(y) V_w(g y) dy|² dg ≤ B^{2|w|} D ∫ |φ|²` for integrable `φ` and `|w| ≤ 2n²`. {lean New.RealPlace.HasSchurBound} {lean New.SchurLe}
- Derivative kernels (4.3.310): for `l` of large gap with entries at most `L`, each word `w` has an integrable kernel `X_w`, with `X_∅ = deg · c_λ` and `X_∅ * X_w = X_w`, `‖X_w‖₂² / deg ≤ ((r + 1)⁴ (L + r + 1 + |w|))^{2|w|}`, and, for bounded measurable `F` with `F * X_∅ = F`, the `F * X_w` are the right derivatives of `F` in the sense above. {lean New.exists_derivative_kernels}
- Idempotent kernels: for `l` of large gap, `deg · c_λ` is a bounded measurable idempotent kernel on `G₁`, with value `deg` at `1`. {lean New.isIdempotentKernel_dsCoeffInFrame} {lean New.IsIdempotentKernel} {lean New.isBoundedMeasurable_formalDegree_mul_dsCoeffInFrame}
- Schur orthogonality: for `F` bounded measurable, transforming under `𝖴` by a character of modulus one and integrable over `𝖴 ∖ G₁`, a bounded idempotent kernel `𝔢` with `F * 𝔢 = F`, an integrable `K` with `𝔢 * K = K` and an integrable `φ`, the squared norm over `𝖴 ∖ G₁` of `(F * K) * φ̌` is at most `(‖K‖₂² / 𝔢(1)) (‖F‖₂² / 𝔢(1)) ‖φ‖₂²`. {lean New.IsBoundedMeasurable.lintegral_sq_convolve_convolve_le}

## Proof
1. Take the derivative kernels `X_w`; as `X_∅ = deg · c_λ`, `F * X_∅ = F`. {lean lines 299-303}
2. Set `V_w = F * X_w`: it is continuous, `V_∅ = F`, each `V_w` is a Bessel function for `rep` by convolution, and the `V_w` are the right derivatives of `F`. {lean lines 304-306}
3. With `𝔢 = deg · c_λ`, `𝔢 * X_w = X_w`; for `|w| ≤ 2n²`, `‖X_w‖₂² / deg ≤ ((r + 1)⁴ (L + r + 1 + |w|))^{2|w|} ≤ B^{2|w|}` by the bound on `B`. {lean lines 307-311}
4. The function `g ↦ ∫ φ(y) V_w(g y) dy` is `V_w * φ̌`. {lean lines 313-315}
5. Schur orthogonality for `𝔢`, bounded, with `𝔢(1) = deg` and `F * 𝔢 = F`, and `K = X_w`, fed by the Bessel law of `F` on `𝖴` and the integrability of `F` and `φ`, bounds its squared norm by `(‖X_w‖₂² / deg) D ‖φ‖₂²`; step 3 gives `B^{2|w|} D ‖φ‖₂²`. {lean lines 316-321}

## About this proof
A Bessel function fixed by the projector `deg · c_λ` of a discrete series of large gap has Schur bounds. Its derivatives are its convolutions with the kernels `X_w`, and Schur orthogonality for the idempotent kernel `deg · c_λ` bounds every smoothed derivative by the norm of its kernel. So the derivative of order `s ≤ 2n²` costs at most `B^{2s}`, against a base constant `‖F‖₂² / deg`. Its user is `exists_besselSystem`, which builds the Bessel functions of the filling data.

## Not opened
- The proofs of the derivative kernels and of Schur orthogonality.
- The definitions of the discrete series coefficient, the unipotent group `𝖴` and its character `ψ`, beyond the words above.
