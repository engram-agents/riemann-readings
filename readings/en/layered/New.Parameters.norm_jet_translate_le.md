## What this proof uses
- Standing assumptions: parameters `P` with `K = ℚ(√−d)`, a level `s` with field `E = K(ζ)` and infinite places `Φ` (1.3.20, 1.3.21); finite index sets `n`, `n′`, and a standard space `V` over `E` on `n′ × n`: all its signs are `+1` and its point is the identity matrix. {lean New.Parameters.norm_jet_translate_le} {lean New.Parameters.E} {lean New.Parameters.Φ} {lean New.Space.IsStd}
- The translate: `Θ₀` is the integral vacuum of `V` (2.4.67), a multiple of the vacuum; `ℋ(ξ)` is the Heisenberg operator of a finite adelic vector `ξ`, and `ω(γ)` the Weil operator of a finite adelic point `γ` of the unitary group. {lean New.Parameters.intVacuum} {lean New.Space.ϱ} {lean New.Space.ω}
- The finite part: the span of the translates of the vacuum by finite Heisenberg operators. It contains the vacuum and is stable under every `ℋ(ξ)` and every `ω(γ)`. {lean New.Space.finitePart} {lean New.Space.vacElem_mem_finitePart} {lean New.Space.rho_finVec_mem_finitePart} {lean New.Space.omega_mem_finitePart}
- The jets: the Taylor series at `0` of the theta function of `F` at a given scale, and its jet along a polynomial `Q`, the value at `0` of `Q(∂)` applied to it; scales are multiples of `jetScale` (2.4.9), and `Ω` is the real number of 1.3.22. {lean New.Space.jetSeries} {lean New.Parameters.jetScale} {lean New.Parameters.bigOmega}
- Conjugate growth (3.1.16): `Q` has it for `σ`, `T`, `L`, `w`, `A` if `‖σ Q(z)‖ ≤ A exp(w + L R)` for all `z`, real `R` with `Σ_i ‖σ z_i‖² ≤ T (2L + 2) R`. {lean New.HasConjugateGrowth}
- The constant: `c_P` is the constant of 1.3.56, and `q₁` the order of the root of unity `ζ` (1.3.9). {lean New.Parameters.constantBound} {lean New.Parameters.q₁}
- Jet conjugation (3.1.1, 3.1.3): for every automorphism `σ` of `ℂ` over `K` there are a scale `ℓ` with `|ℓ|² = 1/Ω` and a `σ`-semilinear map `Λ` such that, for `F` in the finite part, the jets of `Λ F` at scale `ℓ` are the conjugates by `σ` of the jets of `F` at scale `jetScale`, up to the permutation of `Φ` that `σ` induces. {lean New.Parameters.IsJetConjugation} {lean New.Parameters.exists_isJetConjugation}
- The bound for the vacuum (3.1.14): every value of `Λ ℋ(ξ) ω(γ) Θ₀` has norm at most `exp(c_P (q₁ |n′ × n| + 1)²)`. {lean New.Parameters.IsJetConjugation.norm_map_intVacuum_le}
- Moving the scale (3.1.20): the jet along `Q` at `c` times a scale is the jet along `z ↦ Q(c z)` at that scale. {lean New.Parameters.jet_jetSeries_mul}
- Conjugate jets as integrals (3.1.21): if `σ` takes the Taylor series of `F` at scale `jetScale` to that of `F′` at scale `ℓ`, up to the permutation of `Φ` that `σ` induces, then the conjugate of the jet of `F` along `Q` is the integral over `y` of `F′` at the real vector of `y`, times the vacuum `exp(−|y|²/2)`, times the conjugated, permuted `Q` at `ℓ ȳ`, for the measure of 3.1.18. {lean New.Parameters.map_jet_eq_integral}
- Gaussian integrals (3.1.18, 3.1.19): a function bounded by `C exp(−|y|²/λ)` on `ι → ℂ`, `λ > 0`, has integral of norm at most `C λ^|ι|` for Lebesgue measure divided by `π^|ι|`, and the vacuum has modulus `exp(−|y|²/2)`. {lean New.norm_integral_normalizedVolume_le} {lean New.norm_realVac}

## Proof
1. Write `F = ℋ(ξ) ω(γ) Θ₀` and `μ = c_P (q₁ |n′ × n| + 1)²`. The integral vacuum is a multiple of the vacuum, so it lies in the finite part, and so do `ω(γ) Θ₀` and `F`. {lean lines 622-626}
2. Take the scale `ℓ` and the map `Λ` of 3.1.3 for `σ`, and let `Q′` be the polynomial `z ↦ Q(c z)` with `σ` applied to its coefficients and its places permuted by `σ`. {lean lines 627-630}
3. For `y`, put `z = c σ⁻¹(ℓ ȳ)`, places permuted, so that `Q′(ℓ ȳ) = σ Q(z)` and `Σ_i ‖σ z_i‖² = ‖σ c‖²/Ω · |y|² ≤ T (2L + 2) R` for `R = |y|²/(2L + 2)`. Growth, 3.1.19 and 3.1.14 bound the integrand by `A e^(μ+w) exp(−|y|²/(2L + 2))`. {lean lines 631-654}
4. By 3.1.20 and 3.1.21 the conjugate jet is the integral of that integrand, and 3.1.18 with `λ = 2L + 2` bounds its norm by `e^(μ+w) (2L + 2)^|Φ × n′ × n| A`. {lean lines 655-661}

## About this proof
This is Cauchy's estimate (3.1.22) for one finite translate of the integral vacuum, with a constant that does not depend on the automorphism `σ`. Jet conjugation turns the conjugate of a jet into a Gaussian integral at the scale `ℓ`, where `|ℓ|² = 1/Ω`; the hypothesis `‖σ c‖²/Ω ≤ T` is what lets the growth of `Q` be read at the points of that integral. In step 3 the growth `exp(L R)` and the vacuum `exp(−|y|²/2)` combine to `exp(−R)`, and the integral of `exp(−R)` gives the factor `(2L + 2)^|Φ × n′ × n|`. Its user is 3.1.29, which bounds the jets of vacuum combinations term by term.

## Not opened
- The proofs of jet conjugation (3.1.3), of the bound for the vacuum (3.1.14) and of 3.1.18 to 3.1.21.
- The definitions of the Weil representation, the Heisenberg operators, the theta function and its Taylor series, beyond the words above.
