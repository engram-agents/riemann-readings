## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; a filling `S` of shape `𝔰` over `E`, with size parameter `b`, `𝔰` having `ϱ` hyperbolic planes and rank `k`; `T` a conjugation-stable finite set of finite places, with an integral place structure on the product of the completions at `T`, whose skew unit is `δ`; a place datum `F` at `T`. {lean New.Filling.IsFillingData.enorm_normDensity_le_mul_lintegral_normFiberMeasure} {lean New.Shape.k}
- The hypotheses: `F` is a filling datum for `S` at `T`, in particular a large lattice datum whose place character is that of `S` at `T`; `Ψ ≥ 0` on the vectors of rank `k` at `T` is continuous and of compact support; `β` is a hermitian finite adele; `δβ` is skew at `T`, with `δ⁻¹ δβ` the value of `β` at `T`. {lean New.Filling.IsFillingData}
- The sizes of a filling: `1000 (2ϱ + 2) ≤ k`, `(ϱ + 1) [E : ℚ] ≤ 2^(2ϱ)` and `2^(−ϱ) ≤ b⁻⁶`. {lean New.Filling.thousand_mul_le_k} {lean New.Filling.mul_finrank_le_pow} {lean New.Filling.half_pow_le_inv_pow_six}
- Two factors (4.6.181): when the place character is that of `S` at `T`, the density of the product of `Ψ` at `T` and the indicator of the vectors integral off `T` is the product of a Gauss-sum factor and the density of `Ψ` at `T` at the value of `β` at `T`. {lean New.Filling.normDensity_indicator_eq_mul}
- The Gauss-sum factor: the integral, over the self-adjoint `z` whose part at `T`, times a generator of the different, is integral, of the Gauss sum of the standard lattice at `β` with its part at `T` removed. {lean New.Filling.normDensity_indicator_eq_mul}
- The zeta sum: if `n [E : ℚ] ≤ 2^v`, the `n`-th power of the zeta sum `ζ(u + v + 4)` over the ideals of finite index in `Ô` is at most `1 + 2^(−u)`; and a number whose positive power is at most `1 + 2^(−e)` is at most `2`. {lean New.idealZeta_intAdeles_pow_le} {lean New.le_two_of_pow_le_ofReal} {lean New.idealZeta}
- Gauss sums: if `ζ(μ) ≤ 2` and the rank is at least `2 (μ + 1)`, then for every finite adele `Γ` the integral over the self-adjoint finite adeles `z`, for the volume giving each coset of the self-adjoint codifferent measure one, of the modulus of `∫ ψ_f(z (w* w − Γ)/2)` over the standard lattice is at most `ζ(μ) volÔ^k`. {lean New.lintegral_gauss_sum_le_idealZeta} {lean New.Ô}
- Large data (4.7.609): for a large lattice datum the rank `k` is at least `2`, and the place character is trivial on every `x + x̄`. {lean New.Floors.IntegralPlace.IsLargeLatticeData.two_le_card} {lean New.Floors.IntegralPlace.IsLargeLatticeData}
- Fiber measures (4.7.561): at a finite place and in rank at least two, the fiber measures disintegrate the volume along `y ↦ y* y`. {lean New.Floors.IntegralPlace.isDisintegration_normFiberMeasure}
- The local density: given such a disintegration for a hermitian form and a character trivial on every `x + x̄`, the density at `T` of a continuous `f ≥ 0` of compact support, at `δ⁻¹ t` for the skew unit `δ`, has modulus at most the integral of `f` over the fiber with index `t`. {lean New.Floors.IntegralPlace.enorm_localDensity_le}

## Proof
1. The rank satisfies `k ≥ 1000 (2ϱ + 2)`, a size of the filling. {lean lines 432-432}
2. The zeta sum is taken at `μ = 3ϱ + 4`; from `(ϱ + 1) [E : ℚ] ≤ 2^(2ϱ)`, also `[E : ℚ] ≤ 2^(2ϱ)`. {lean lines 433-435}
3. The zeta sum with `u = ϱ`, `v = 2ϱ` and `n = 1` gives `ζ(3ϱ + 4) ≤ 1 + 2^(−ϱ)`, which is at most `1 + b⁻⁶`. {lean lines 436-438}
4. By step 1, the rank `k` is at least `2 (μ + 1) = 2 (3ϱ + 5)`. {lean lines 439-440}
5. As the place character of `F` is that of `S`, the density is the product of the two factors (4.6.181), and its modulus is the product of their moduli. {lean lines 441-441}
6. Each factor is bounded separately. {lean lines 442-442}
7. The modulus of the Gauss-sum factor is at most the integral of the moduli over all self-adjoint `z`. By step 3 and the positive-power fact, `ζ(3ϱ + 4) ≤ 2`, so with step 4 the Gauss-sum bound gives at most `ζ(3ϱ + 4) volÔ^k ≤ (1 + b⁻⁶) volÔ^k`. {lean lines 443-446}
8. The local density bound, for the standard form, the fiber measures (rank at least two, as `F` is large) and the index `δβ`, as `δ⁻¹ δβ` is the value of `β` at `T`, bounds the factor at `T` by the integral of `Ψ` over the sphere `y* y = β` at `T`. {lean lines 447-449}

## About this proof
This is an upper bound form of the factorization of the density into local densities in Siegel–Weil theory. The factor at `T` is kept, as an integral of `Ψ` over a sphere for a fiber measure; the rest is one integral of Gauss sums, bounded by the convergence of the singular series, `(1 + b⁻⁶) volÔ^k`, using only the sizes of the filling. Its user is Siegel's formula as an upper bound at one norm (4.6.195), where it bounds the density in step 5.

## Not opened
- The proofs of the two-factor formula, the zeta and Gauss-sum bounds, the disintegration and the local density bound.
- The definitions of fillings, filling data, place structures and fiber measures, beyond the words above.
