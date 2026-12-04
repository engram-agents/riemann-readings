## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; weights `μ` at the infinite places of `E`; a natural `k` with `k ≤ μ` at every infinite place. {lean New.Exchange.exists_analytic_extension_functional_equation}
- Split tame characters: such a character `𝔠` of weight `μ` has a character `ν` of `[U(1)]` of weight `μ`, positive at every infinite place, with a tame part nontrivial exactly on a nonempty finite set `S` of places disjoint from its conjugate. `L^S(z, ν)` is the Euler product of the base change of `ν` at real `z`, outside `S` and its conjugate. {lean New.Exchange.SplitTameChar}
- The completed value: `L♯(z) = |L^S(z, ν)| Q(z)`, where `Q(z) = ∏_{w ∈ S} q_w^(z − 1/2)` and `q_w > 1` is the order of the residue field at `w`. {lean New.Exchange.lSharp} {lean New.FinPlace.q_bounds}
- The archimedean zeta integral: for natural weights `m`, `I_m(z)` is the integral of the test function times the archimedean character at real `z`. If `k ≤ m` at every infinite place, it is positive and analytic for `z > −k`. {lean New.Exchange.gammaIntegral} {lean New.Exchange.gammaIntegral_pos} {lean New.Exchange.analyticOnNhd_gammaIntegral}
- The scale: `α₀` is the idele of the Weil data that fixes the measures, with idele norm `|α₀| > 0`; the factor `|α₀|^z Q(z)` is analytic in `z`. {lean New.WeilData.scaleIdele} {lean New.ideleAbs_pos} {lean New.Exchange.analyticAt_ideleAbs_rpow_mul_prod_rpow}
- The zeta integral: for natural weights `m` there are `b, b′ > 0` such that each split tame `𝔠` of weight `m` has `η ≠ 0`, `ε`, `ε′` with `|ε| = b`, `|ε′| = b′`, and `𝒵` analytic on ℝ with `𝒵(z) = ε P(z)` and `𝒵(1 − z) = ε′ P(z)` for `z ≥ 1`, `P(z) = |α₀|^z Q(z) L^S(z, ν) I_m(z) η`. {lean New.Exchange.exists_analyticOnNhd_eq_L_mul_gammaIntegral}

## Proof
1. The weights are natural, as `μ ≥ k ≥ 0`: write `μ = m`, so `k ≤ m` at every infinite place. {lean lines 377-380}
2. The zeta integral gives `b` and `b′`. Put `C(z) = b′ |α₀|^z I_m(z) / (b |α₀|^(1−z) I_m(1 − z))`, which does not depend on the character and is positive for `1 ≤ z < k + 1`, as then `z > −k` and `1 − z > −k`. {lean lines 381-391}
3. For `𝔠` it gives `η, ε, ε′, 𝒵`. Let `F(z) = ε |α₀|^z Q(z) I_m(z) η`; on `z > −k`, `F` is analytic with no zero, and `|F(z)| = b |α₀|^z Q(z) I_m(z) |η|`. {lean lines 392-405}
4. Put `Λ = 𝒵/F`, analytic on `z > −k`. For `z ≥ 1`, `Λ(z) = ε P(z)/F(z) = L^S(z, ν)`. {lean lines 406-410}
5. For `1 ≤ z < k + 1`, `|𝒵(1 − z)| = b′ |α₀|^z Q(z) |L^S(z, ν)| I_m(z) |η|`, and `|F(1 − z)| = b |α₀|^(1−z) Q(1 − z) I_m(1 − z) |η|` by step 3, as `1 − z > −k`. Dividing by `|F(1 − z)|` and multiplying by `Q(1 − z)` gives `|Λ(1 − z)| Q(1 − z) = C(z) |L^S(z, ν)| Q(z) = C(z) L♯(z)`. {lean lines 411-419}

## About this proof
This is Tate's thesis in absolute values on a real interval, and the analysis is all in the zeta integral: one function `𝒵`, analytic on ℝ, equals the completed product `P` at `z` and at `1 − z`, up to the constants `ε`, `ε′`. Dividing by the factors of `P` other than `L^S`, which are analytic and nonzero for `z > −k` because `k ≤ m`, gives the extension `Λ`; comparing the two formulas gives the functional equation. Taking absolute values lets `ε`, `ε′` enter only through `b`, `b′`, so `C` is the same for every character. Its user is `exists_analytic_extension_ne_zero`, which shows `Λ` has no zero at the integers above `−k`.

## Not opened
- The proof of the zeta integral (Tate's thesis for these characters), and of the positivity and analyticity of `I_m`.
- The definitions of the Weil data, the base change and its Euler product, and the idele norm, beyond the words above.
