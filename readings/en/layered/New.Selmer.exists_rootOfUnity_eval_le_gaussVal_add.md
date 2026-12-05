## What this proof uses
- Standing assumptions: a prime `ℓ`; `ℤ̄_ℓ` the integral elements of `ℚ̄_ℓ`, with the valuation `v` on `ℤ̄_ℓ`, `v(ℓ) = 1` and `v(0) = ∞`; a polynomial `g` over `ℤ̄_ℓ` in one variable `Y`; `ρ ≥ 0` rational, `h₀` natural, and reals `B, δ ≥ 0`. {lean New.Selmer.exists_rootOfUnity_eval_le_gaussVal_add} {lean New.intQpBar} {lean New.ellVal}
- The radii (7.4.262, 7.4.269, 7.4.270): `ρ_h = 1/φ(ℓ^h)`, with `φ` Euler's totient, and `H` is the set of `h` with `1 ≤ h ≤ h₀` and `ρ_h ≤ ρ`. {lean New.Selmer.rootRadius} {lean New.Selmer.radiusExponents} {lean New.Selmer.mem_radiusExponents}
- The Gauss valuation: for `g = ∑ c_n Y^n` over `ℤ̄_ℓ` and rational `r ≥ 0`, `v_r(g) = inf_n (v(c_n) + r n)` in `[0, ∞]`. {lean New.Selmer.gaussVal}
- Roots of one valuation (7.4.272, 7.4.273): `R_r` is the multiset of roots of `g` in `ℤ̄_ℓ` of valuation `r`, counted with multiplicity; each of them has valuation `r`. {lean New.Selmer.rootsOfValuation} {lean New.Selmer.ellVal_of_mem_rootsOfValuation}
- Few roots (7.4.278): if `B < δ ∑_{h ∈ H} 1/(h + 1)` and `v_ρ(g) ≤ B`, then some `h ∈ H` has `#R_{ρ_h} ρ_h ≤ δ/(h + 1)`. {lean New.Selmer.exists_card_rootsOfValuation_mul_le}
- Units (7.4.282): if `v(α) > 0`, then `1 + α` is a unit of `ℤ̄_ℓ`. {lean New.Selmer.isUnit_one_add_of_ellVal_pos}
- Averaging over roots of unity (7.4.281): for `h` and a multiset `R` in `ℤ̄_ℓ` with `1 + α` a unit for every `α ∈ R`, some primitive `ℓ^h`-th root of unity `ζ` has `∑_{α ∈ R} min(v(ζ − 1 − α), 1) ≤ #R ρ_h (h + 1)`. {lean New.Selmer.exists_sum_min_ellVal_sub_le}
- Roots of unity (7.4.265): for `h ≥ 1` and a primitive `ℓ^h`-th root of unity `ζ`, `v(ζ − 1) = ρ_h`. {lean New.Selmer.ellVal_sub_one_eq_rootRadius}
- The value at a point (7.4.275): if `v(y) = r`, then `v(g(y)) + #R_r r = v_r(g) + ∑_{α ∈ R_r} v(y − α)`. {lean New.Selmer.ellVal_eval_add_card_mul}

## Proof
1. Few roots gives `h ∈ H`, so `h ≥ 1`, with `#R ρ_h ≤ δ/(h + 1)` for `R = R_{ρ_h}`. {lean lines 305-308}
2. Each `α ∈ R` has `v(α) = ρ_h > 0`, so `1 + α` is a unit. {lean lines 309-310}
3. Averaging gives a primitive `ℓ^h`-th root of unity `ζ` with `∑_{α ∈ R} min(v(ζ − 1 − α), 1) ≤ #R ρ_h (h + 1) ≤ δ`. {lean lines 311-313}
4. Each term of that sum is at most `δ < 1`, so `v(ζ − 1 − α) < 1` and the minimum is `v(ζ − 1 − α)`. {lean lines 314-321}
5. As `v(ζ − 1) = ρ_h`, the value at `ζ − 1` gives `v(g(ζ − 1)) ≤ v(g(ζ − 1)) + #R ρ_h = v_{ρ_h}(g) + ∑_{α ∈ R} v(ζ − 1 − α)`, and by steps 3 and 4 the sum is at most `δ`. {lean lines 322-329}

## About this proof
This is the case of one variable (7.4.283) of the search for roots of unity at which polynomials are hardly more divisible than at given points. The value of `g` at a point of valuation `ρ_h` exceeds the Gauss valuation `v_{ρ_h}(g)` only through the roots of `g` of that valuation which the point comes close to. The harmonic bound chooses a radius with few such roots, and averaging over the primitive `ℓ^h`-th roots of unity, which all have `v(ζ − 1) = ρ_h`, finds one that stays far from them. Its user, 7.4.287, applies it to a product of one-variable polynomials to move one coordinate.

## Not opened
- The proofs of the few-roots bound (7.4.278), of the averaging (7.4.281) and of the value at a point (7.4.275).
- The definitions of `ℚ̄_ℓ` and of its valuation, beyond the words above.
