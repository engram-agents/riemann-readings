## What this proof uses
- Standing assumptions: parameters `P` and a tower exponent `s`; a standard hermitian space `V` of rank `𝔫` over `E = E_s`, with Weil model `𝒮 V`; a prime `p` with an embedding `ιₚ` of `ℂ` in `ℂ_p`; the curve `ℂ / Ω₀ 𝓞_K`, `Ω₀` the fixed period of `K = ℚ(√−d)`, with theta function `θ`; an integer `δ ≠ 0` of `K`. {lean New.Parameters.norm_jet_jetSeries_le_one} {lean New.Parameters.cmCurve} {lean New.Parameters.cmPeriod}
- Standard data (2.4.69): for an integer `δ` of `K`, the span over the complex numbers that `ιₚ` makes integral of the translates of the integral vacuum by the points that `δ` makes integral above `p`. {lean New.Parameters.standardData} {lean New.embValRing}
- Theta series and jets: for a complex scale `c`, the series of `g ∈ 𝒮 V` at `c z` is the Taylor series of its theta function at `c z`; for a polynomial `G`, the jet `G(∂)F(0)` of a series `F` is the sum over exponents `α` of `α!` times both `α`-th coefficients. {lean New.Space.jetSeries} {lean New.jet}
- Scales: `ς = √(2π / √d) / Ω₀`, the period factor `ϖ` (2.4.8), and the jet scale `ϖ ς` (2.4.9). {lean New.Parameters.areaScale} {lean New.Parameters.periodFactor} {lean New.Parameters.jetScale}
- Isogenies: if multiplication by `ρ` maps one lattice into another, then `ρ ρ̄` times the first area is a natural number times the second; areas are positive. {lean New.exists_isIsogeny_of_mul_mem_lattice} {lean New.area_pos}
- The product formula (2.4.177): for `δ ≠ 0` with `δ δ̄ = Q` and standard data `𝔣` of level `δ`, some resolution `u_j`, `λ_j` with finite images integral above `p` has the series of `𝔣` at `δ̄ ς z`, read in `ℂ_p`, equal to `Ξ^Q` times an integral series `H` in the `y(u_j† z)`, where `Ξ = ∏ θ(u_j† z)^(λ_j)`. {lean New.Parameters.exists_jetSeries_map_eq_thetaProd_pow_mul} {lean New.CMLattice.thetaProd} {lean New.daggerForms}
- Integral forms (2.4.108): if the finite image of `u_j` is integral above `p`, each coefficient of the form `u_j† z`, read in `ℂ_p` and times `ιₚ(ϖ)`, has absolute value at most `1`. {lean New.Parameters.norm_periodFactor_mul_daggerForms_le_one}
- Scaling (2.3.72-2.3.75): multiplying the scale by `ρ` scales the variables of the series by `ρ`, a ring map turns this into a scaling by its image, and scaling by `ρ` multiplies the forms of `Ξ` by `ρ` and keeps a series integral in the `y(μ_j z)` integral in the `y(ρ μ_j z)`. {lean New.Space.jetSeries_mul_eq_rescale} {lean New.map_rescale} {lean New.CMLattice.rescale_thetaProd} {lean New.CMLattice.rescale_mem_multiSeriesRing}
- Jets of products (2.4.96): on a CM lattice for a prime `d ≡ 7` modulo `8`, such as `ℂ/Ω₀𝓞_K`, for forms `μ_j = d ν_j` with `|ν_j| ≤ 1`, an integral series `H` in the `y(μ_j z)` and a polynomial with integral coefficients, the jet of `(∏ θ(μ_j z)^(λ_j))^Q H` has absolute value at most `1`. {lean New.CMLattice.norm_jet_thetaProd_pow_mul_le_one} {lean New.CMLattice.multiSeriesRing}
- Jets and ring maps: a ring map applied to a jet is the jet of the mapped polynomial on the mapped series. {lean New.map_jet}

## Proof
1. Multiplication by `δ` maps the lattice `Ω₀ 𝓞_K` into itself, so `δ δ̄` times its area is a natural number `Q` times its area, and `δ δ̄ = Q` as the area is positive. {lean lines 63-70}
2. The product formula gives the resolution `u_j`, `λ_j` and the integral series `H`; let `ρ = d ϖ`. {lean lines 71-72}
3. Let `ν_j` be the form `u_j† z` with its coefficients read in `ℂ_p` and times `ιₚ(ϖ)`; by integral forms `|ν_j| ≤ 1`. Then `ιₚ(ρ) u_j† z = d ν_j`, and by scaling `H(ιₚ(ρ) z)` is integral in the `y(d ν_j z)`. {lean lines 73-79}
4. As `δ̄ d ϖ ς = ρ · δ̄ ς`, scaling the product formula by `ρ` gives the series of `𝔣` at `δ̄ d ϖ ς z`, read in `ℂ_p`, as `(∏ θ(d ν_j z)^(λ_j))^Q H(ιₚ(ρ) z)`. {lean lines 80-88}
5. So `ιₚ` of the jet is the jet of `G`, read in `ℂ_p`, on this product, and jets of products bound it by `1`. {lean lines 89-90}

## About this proof
This shows that every derivative at `0` of the theta series of standard data, at the scale `δ̄ d ϖ ς`, is integral at `p`. The product formula writes the series at the scale `δ̄ ς` as a power of a theta product times an integral series; multiplying the scale by `ρ = d ϖ` turns the forms `u_j† z` into `d` times forms with integral coefficients, which is the shape that the integrality of jets of theta products needs. Its users are the integrality at all primes (2.4.179), which takes homogeneous polynomials and general scales, and a bound on a kernel (3.1.63).

## Not opened
- The proofs of the product formula, the isogeny lemma, integral forms, the scaling lemmas and the integrality of jets of products.
- The definitions of the Weil model, the integral vacuum, theta functions, resolutions, the period factor and the coordinate `y` of the curve, beyond the words above.
