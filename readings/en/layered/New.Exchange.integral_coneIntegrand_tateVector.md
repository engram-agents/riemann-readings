## What this proof uses
- Standing assumptions: a field `E` with a CM type and Weil data; spaces `W` of rank `0` and `W′` over `E`, the signs `s′` of `W′` taking each of `1` and `−1` once; a base-adapted splitting `A` (orthonormal at the infinite places, integral at the finite ones) of `W′` as `W` plus a hyperbolic plane; weights `m_w ∈ ℕ` at the infinite places `w`; a side `β`; a real `x`. {lean New.Exchange.integral_coneIntegrand_tateVector} {lean New.Exchange.IsBaseAdapted}
- The archimedean zeta integral: `I_m(x) = ∫ e^(−Σ_w |a_w|²) ∏_w |a_w|^(2m_w) |a|^x da` over the archimedean ideles `a`, for the Haar measure, where `|a| = ∏_w |a_w|²` is the norm of the idele that is `a` at the infinite places and `1` at the finite ones. {lean New.Exchange.gammaIntegral} {lean New.Exchange.gammaWeight} {lean New.ideleAbs} {lean New.Exchange.realIdele}
- The test vector of `W′`: on `Hom(W′, W′)`, the Fock vector of the product over `w` of the `m_w`-th powers of the diagonal variables at `w`. {lean New.Exchange.tateVector}
- The cone integrand of side `β` and exponent `z`: for `A` on both sides, at `(k, a)` with `k` in the maximal compact subgroup of the adelic unitary group `U(W′)` and `a` an archimedean idele, the line term of side `β` at `a` of the vector acted on by `k`'s archimedean part (Weil representation; target weight of `m` on its copy of `U(W′)`, `0` on the other), times `∏_w (a_w/|a_w|)^(2m_w) |a|^z`. {lean New.Exchange.coneIntegrand} {lean New.maxCompact}
- The cone integrand of the test vector: for `A` and `s′` as above, for every `z` and every `(k, a)`, the cone integrand of side `β` and exponent `z` of the test vector is `e^(−Σ_w |a_w|²) |a|^z ∏_w |a_w|^(2m_w)` times the vacuum. {lean New.Exchange.coneIntegrand_tateVector} {lean New.Fock.vacVector}

## Proof
1. Let `f(a) = e^(−Σ_w |a_w|²) ∏_w |a_w|^(2m_w) |a|^x`, the integrand of `I_m(x)`. {lean lines 206-206}
2. By the cone integrand of the test vector at `z = x`, the integrand at `(k, a)` is `f(a)` times the vacuum, whatever `k` is. {lean lines 207-212}
3. The integral, for the product of the Haar measures, of a function of `a` alone is the volume `ω` of the maximal compact subgroup times its integral in `a`. So the integral is `I_m(x) ω` times the vacuum. {lean lines 213-214}

## About this proof
For the test vector, the cone integral on either side `β` of Poisson's formula separates its two variables. The compact variable `k` drops out of the integrand and contributes only the volume `ω` of the maximal compact subgroup. The archimedean idele `a` gives the zeta integral `I_m(x)`. The whole proof is the one formula for the cone integrand of the test vector, followed by the integral of a function of the second variable over a product measure. Its user is `exists_analyticOnNhd_eq_L_mul_gammaIntegral`.

## Not opened
- The proof of the cone integrand of the test vector.
- The definitions of the line term, the Fock space and its vacuum, and the maximal compact subgroup.
