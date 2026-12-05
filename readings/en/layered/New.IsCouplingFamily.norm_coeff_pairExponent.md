## What this proof uses
- Standing assumptions: a prime `p`, with `ℂ_p`, its valuation `v` and its integers `𝒪`; a finite set `Φ` and a subset `Φ₀`; a partner rule `pr`, with `pr_s τ` the partner of `τ` for the exponent `s`; exponents `e_τ`; coefficients `l_(s,b) ∈ 𝒪`; and whole numbers `j_τ`. {lean New.IsCouplingFamily.norm_coeff_pairExponent}
- The coupling sum (2.1.26, 2.1.33): `Ξ = Σ_s Σ_b l_(s,b) Γ_s^(p^b)` over odd `s`, `Γ_s` the sum of all `z_τ^(p^s) z_(pr_s τ)`; it has no constant term. {lean New.couplingSum} {lean New.constantCoeff_couplingSum}
- A coupling family (2.5.57): odd exponents `e_τ` for `τ ∈ Φ₀`, with partners `τ⁺ = pr_(e_τ) τ`, each coupling `z_τ^(p^(e_τ)) z_(τ⁺)` of strictly lowest degree among the `z_(τ₁)^(p^s) z_(τ⁺)` with `τ₁ ∈ Φ₀`, `s` odd and `pr_s τ₁ = τ⁺`. {lean New.IsCouplingFamily}
- The degrees (2.5.58, 2.5.59): `ν′` is the degree of `∏_(τ∈Φ₀) z_τ^(p^(e_τ) j_τ)` and `ν″` that of `∏_(τ∈Φ₀) z_(τ⁺)^(j_τ)`; `|j| = Σ_(τ∈Φ₀) j_τ`, and `ν″! = ∏_u (ν″_u)!`. {lean New.powerDegree} {lean New.partnerDegree}
- The substitutions (2.5.25, 2.5.74): `copySubst ω` puts `Σ_i ω_i z_i` for `z`, in copies `z_i`; `couplingSubst δ` puts `z_0 = δ_0 z′ + z″` and `z_c = δ_c z′` for `c ≠ 0`, in two copies `z′`, `z″`. {lean New.copySubst} {lean New.couplingSubst}
- The pair exponent (2.5.68, 2.5.70): `(ν′, ν″)` is the exponent of the monomial `z′^ν′ z″^ν″`, and the product of the factorials of its entries is `ν′! ν″!`. {lean New.pairExponent} {lean New.prod_factorial_pairExponent}
- The partner variables (2.5.78): `z′^ν′` times the product, over `τ ∈ Φ₀`, of `j_τ` factors `z″_(τ⁺)` is `z′^ν′ z″^ν″`. {lean New.monomial_mul_prod_X_partner}
- Jets: the pairing of a polynomial `P` with a series `G` is `P(∂)G(0)`; for a monomial `λ z^α` it is `λ α!` times the coefficient of `z^α` in `G`. {lean New.jet} {lean New.jet_monomial}
- Derivatives in `z″` (2.5.79): if `|η| > 1`, `F = W exp(η Ξ)` with `W`, `Ξ` integral, `W` a unit and `Ξ(0) = 0`, `δ_0 = 1` and `G = ∏_c F` under `couplingSubst δ`, then the pairing of `P` times a product of `q` variables `z″_u` with `G` is `η^q` times the pairing of `P` with `g G`, for some integral `g`, independent of `P`, with `g(z′, 0) ≡ ∏ ∂_u Ξ` modulo the maximal ideal. {lean New.exists_jet_prod_copySubst_couplingSubst}
- Setting `z″ = 0` (2.5.30): setting every copy but the `i`-th to zero turns `F(Σ_i ω_i z_i)` into `F(ω_i z)`. {lean New.killCompl_copySubst}
- A unit coefficient (2.5.73): for a coupling family with `l_(s,0)` units for odd `s`, if integral `g ≡ ∏_(τ∈Φ₀) Ξ_τ^(j_τ)` modulo the maximal ideal, `Ξ_τ = ∂Ξ/∂z_(τ⁺)`, and integral `U` has constant term `1`, then the coefficient of `z^ν′` in `g U` is a unit. {lean New.IsCouplingFamily.norm_coeff_powerDegree}
- The conclusion: for a coupling family, `l_(s,0)` units for odd `s`, `|η| > 1`, `F = W exp(η Ξ)` with `W` an integral unit, `δ_0 = 1` and `∏_c F(δ_c z) = U` integral with constant term `1`, the coefficient of `z′^ν′ z″^ν″` in `G = ∏_c F` under `couplingSubst δ` has valuation `|j| v(η) − v(ν″!)`. {lean New.IsCouplingFamily.norm_coeff_pairExponent}

## Proof
1. As `Ξ` has no constant term (2.1.33), 2.5.79 applies to the partner variables, `z″_(τ⁺)` taken `j_τ` times for each `τ ∈ Φ₀`, `|j|` in all: with 2.5.78, the pairing of `z′^ν′ z″^ν″` with `G` is `η^|j|` times the pairing of `z′^ν′` with `g G`. {lean lines 373-386}
2. Put `z″ = 0`: `G` becomes `∏_c F(δ_c z′) = U` by 2.5.30, and `g` becomes `∏_(τ∈Φ₀) Ξ_τ^(j_τ)` modulo the maximal ideal. {lean lines 387-394}
3. So, by 2.5.73, the coefficient of `z′^ν′` in `g G`, which is that of `z^ν′` in `g(z′, 0) U`, is a unit. {lean lines 395-398}
4. Pairings with monomials are factorials times coefficients (jets; 2.5.70), so dividing by `ν′! ≠ 0` gives `ν″!` times the coefficient of `z′^ν′ z″^ν″` in `G` equal to `η^|j|` times that unit. {lean lines 399-407}
5. Taking norms, the coefficient has norm `|η|^|j| / |ν″!|`, that is valuation `|j| v(η) − v(ν″!)`. {lean lines 408-408}

## About this proof
This reads off one coefficient of the product of copies exactly. Differentiating `G` `j_τ` times in each partner variable `z″_(τ⁺)` brings out a factor `η` from `exp(η Ξ)` each time, together with `∂Ξ/∂z_(τ⁺)`; at `z″ = 0` the product is the integral series `U`, and the coupling family makes the coefficient of `z′^ν′` in `∏ Ξ_τ^(j_τ) U` a unit. What remains is the factorial `ν″!` from passing between derivatives and coefficients. Its user is the bound on the least valuation at an inert prime (2.5.86), which applies it to a rescaled theta product.

## Not opened
- The proofs of 2.5.73, 2.5.78 and 2.5.79.
- The definitions of the coupling sum, the substitutions, jets and the reduction modulo the maximal ideal, beyond the words above.
