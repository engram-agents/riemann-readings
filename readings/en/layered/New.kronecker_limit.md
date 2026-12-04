## What this proof uses
- Standing assumptions: a period pair `L` with lattice `Λ` in `ℂ`, the area `A` of its period parallelogram, the discriminant `Δ = g₂³ − 27 g₃²` of `L`, and a real `λ > 0`. {lean New.kronecker_limit} {lean PeriodPair.area}
- The lattice as `α(ℤτ + ℤ)` (`exists_lattice_eq_mul_tau`): some `α ≠ 0` and `τ` in the upper half plane enumerate `Λ` by `(μ, ν) ↦ α(μτ + ν)`, and then `A = |α|² Im τ`. {lean New.exists_lattice_eq_mul_tau}
- The beta factor (`betaFactor`): `G_y(s) = √π Γ(s − 1/2) / Γ(s) · y^(1 − 2s)`, for `s > 1/2` the integral `∫ |z + ξ|^(−2s) dξ` over the real line when `Im z = y > 0`; `G_y(1) = π / y`, with derivative `−(2π / y)(log 2 + log y)` at `1`. {lean New.betaFactor} {lean New.integral_shiftedTerm} {lean New.betaFactor_one} {lean New.hasDerivAt_betaFactor}
- The regular part (`regularPart`): for `τ = u + iy`, `y > 0`, the sum `Σ |μτ + ν|^(−2s)` over `ℤ²`, its term at `(0, 0)` being `0`, converges for `s > 1`; for `1 < s < 2`, times `s − 1` it is `(s − 1) T(s) + G_y(s)`, where `T = T_(u, y)` is the regular part, continuous from the right at `1`. {lean New.regularPart} {lean New.summable_norm_mul_add_rpow} {lean New.sub_one_mul_tsum_norm_mul_add_rpow} {lean New.continuousWithinAt_regularPart}
- The regular part at `1` (`regularPart_one`): `T(1) = 2(−(2π / y) log |P| + π² / 6 + (π / y) γ)`, with `P = ∏_(h≥1) (1 − q^h)`, nonzero by Mathlib, `q = e^(2πiτ)`, and `γ` Euler's constant. {lean New.regularPart_one}
- The discriminant (`g₂_pow_three_sub_g₃_sq_eq_discriminant`): if `Λ` is `α(ℤτ + ℤ)`, then `Δ = (2π / α)¹² Δ(τ)`, with `Δ(τ) = q ∏_(h≥1) (1 − q^h)^24` the modular discriminant. {lean New.g₂_pow_three_sub_g₃_sq_eq_discriminant}
- The conclusion: for `λ > 0` some real function `F` has `F(1) = πλ`, right derivative `F(1)(2γ − log(A / (λπ²)) − log |Δ| / 6)` at `1`, and, for `1 < s < 2`, the series `(s − 1) Σ_(l∈Λ) (|l|² / (λA))^(−s)` converging to `F(s)`, the term `l = 0` being `0`. {lean New.kronecker_limit}

## Proof
1. Write `Λ = α(ℤτ + ℤ)`, `τ = u + iy`, so `A = |α|² y`; let `T` be the regular part and `G = G_y`, with `G(1) = π / y`. {lean lines 351-354}
2. Take `F(s) = ((s − 1) T(s) + G(s)) (λy)^s`; then `F(1) = (π / y) λy = πλ`. {lean lines 355-356}
3. From the right at `1`, `(s − 1) T(s)` has derivative `T(1)`, as `T` is continuous from the right; `G` has the derivative of the beta factor, and `(λy)^s` has derivative `log(λy) · λy`. {lean lines 357-365}
4. `T(1)` is given by the regular part at `1`; `log |Δ| = 12(log 2 + log π − log |α|) − 2πy + 24 log |P|`, as `|q| = e^(−2πy)` and `P ≠ 0`; and `log(A / (λπ²)) = 2 log |α| + log y − log λ − 2 log π`. {lean lines 366-378}
5. By the product rule, the right derivative `F′(1)` is `F(1)(2γ − log(A / (λπ²)) − log |Δ| / 6)`. In the claimed value `log |α|` and `log π` cancel; the `log |P|`, `π²/6` terms of `T(1)` match the `24 log |P|`, `−2πy` of `log |Δ|`; the `log 2`, `log y`, `log λ` terms agree. {lean lines 379-386}
6. For `1 < s < 2`, `(s − 1) Σ |μτ + ν|^(−2s) = (s − 1) T(s) + G(s)`; multiplying by `(λy)^s`, each term is `(s − 1)(|l|² / (λA))^(−s)` for `l = α(μτ + ν)`, as `|α|²` cancels. {lean lines 387-396}

## About this proof
This is Kronecker's first limit formula, as a limit from the right at `s = 1` for real `s`: the Epstein zeta function `Σ (|l|² / A)^(−s)` of a lattice is `π / (s − 1) + π(2γ − log(A |Δ|^(1/6) / π²)) + o(1)`, here with a scale `λ`. The proof writes the lattice as `α(ℤτ + ℤ)`, splits the sum into the beta factor, which carries the pole, and a regular part, and evaluates the regular part at `1` through `log |P|`, which the discriminant also carries. The statement is a limit from the right at `s = 1`, so the lattice sum is never continued. Its user is `New.CMLattice.sum_kronecker_terms`, which adds its constant terms, with the one scale `2/√d`, over one lattice in each ideal class of `ℚ(√−d)`, for the formula of Chowla and Selberg (`New.CMLattice.chowla_selberg`).

## Not opened
- The proofs of the lemmas on the beta factor, of `P ≠ 0`, the regular part and its value at `1`, the lattice as `α(ℤτ + ℤ)`, and the discriminant.
- The definitions of period pairs, `g₂`, `g₃`, the modular discriminant and Euler's constant, beyond the words above.
