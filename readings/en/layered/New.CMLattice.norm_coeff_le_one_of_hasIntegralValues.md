## What this proof uses
- Standing assumptions: a prime `d ≡ 7 mod 8`; a CM lattice `C` for `d`: a lattice `Λ` stable under the integers of `ℚ(√−d)`, a point `t ∉ Λ` with `2t ∈ Λ` and neither `ω t` nor `ω̄ t` in `Λ`, `ω = (1 + √−d)/2`, scaled so that `℘''(t) = 2`, and `a₁` with `a₁² = 12 ℘(t)`; a prime `p` with a ring map `ιₚ : ℂ → ℂ_p`; `f : ℂ → ℂ` and `m`. {lean New.CMLattice.norm_coeff_le_one_of_hasIntegralValues} {lean New.CMLattice} {lean New.PrimeSevenModEight} {lean New.PadicPlace}
- The functions: `θ` is the twisted translate of `σ` by `t` in degree `1`, normalised to `1` at `0`; `ξ(z) = ℘(z + t) − ℘(t)` and `η(z) = (℘′(z + t) − a₁ ξ(z))/2`. {lean New.CMLattice.θ} {lean New.CMLattice.translatedX} {lean New.CMLattice.translatedY}
- Torsion values: `u` is torsion if `q u ∈ Λ` for some natural `q ≠ 0`; the torsion value `G[u]` in a degree is the value at `0` of the translate of `G` by `u`, twisted for that multiple of the hermitian form; `f` has integral values in degree `m` if `‖ιₚ f[u]‖ ≤ 1` at every torsion `u`. {lean New.CMLattice.IsTorsion} {lean New.CMLattice.torsionValue} {lean New.CMLattice.HasIntegralValues} {lean New.valRingCp}
- Halving points: `t_i = t / 2^i`; each `t_{i+1}` is torsion, and so is `−u` for torsion `u`. {lean New.CMLattice.halvingPoint} {lean New.CMLattice.isTorsion_halvingPoint} {lean New.CMLattice.IsTorsion.neg}
- Units: `‖ιₚ θ[t_{i+1}]‖ = 1` in degree `1`, and `θ[−u] = θ[u]`; `‖ιₚ ξ′(t_{i+1})‖ = 1`. {lean New.CMLattice.norm_torsionValue_theta_halvingPoint} {lean New.CMLattice.torsionValue_theta_neg} {lean New.CMLattice.norm_deriv_translatedX_halvingPoint}
- Integrality at a unit point: let `u` be torsion with `‖ιₚ θ[u]‖ = 1`. Then `u + t ∉ Λ`; `η(u)` is integral; and if `f` has integral values in degree `m` and `f(u) = θ(u)^m c`, then `‖ιₚ c‖ ≤ 1`. {lean New.CMLattice.add_t_notMem_of_norm_eq_one} {lean New.CMLattice.norm_translatedY_le_one} {lean New.CMLattice.HasIntegralValues.norm_le_one_of_eq_theta_pow_mul}
- Parity: `ξ` is even, and `η(z) − η(−z) = ξ′(z)`, with `ξ′` the derivative of `ξ`. {lean New.CMLattice.translatedX_neg} {lean New.CMLattice.translatedY_sub_translatedY_neg}
- Interpolation: a polynomial whose values at the nodes `ξ(t_{i+1})`, `i ≥ 0`, have `ιₚ`-images of norm at most `1` has every coefficient so. {lean New.CMLattice.norm_coeff_le_one_of_norm_eval_halvingPoint_le_one}

## Proof
1. Bound the values of `P₁`, then of `P₀`, at the nodes, and interpolate; let `v_i = t_{i+1}` and `F(u) = P₀(ξ(u)) + η(u) P₁(ξ(u))`. {lean lines 400-403}
2. Each `v_i` is torsion with `‖ιₚ θ[v_i]‖ = 1`. {lean lines 404-406}
3. At a torsion `u` with `‖ιₚ θ[u]‖ = 1`, `u + t ∉ Λ`, so `f(u) = θ(u)^m F(u)`, and `ιₚ F(u)` is integral. {lean lines 407-409}
4. As `ξ` is even and `η(z) − η(−z) = ξ′(z)`, `ξ′(v_i) P₁(ξ(v_i)) = F(v_i) − F(−v_i)`, integral by step 3 at `v_i` and at `−v_i`, where `θ[−v_i] = θ[v_i]`; as `ξ′(v_i)` is a unit, `P₁(ξ(v_i))` is integral. {lean lines 410-418}
5. `ιₚ P₀(ξ(v_i)) = ιₚ F(v_i) − ιₚ η(v_i) · ιₚ P₁(ξ(v_i))`, integral as `η(v_i)` is. {lean lines 419-424}
6. Interpolation at the nodes `ξ(v_i)` gives the coefficients of `P₀` and of `P₁`. {lean lines 425-426}

## About this proof
This is the interpolation half of the integrality principle in one variable: a function written as `θ^m (P₀(ξ) + η P₁(ξ))` off `t + Λ`, with integral torsion values, has `P₀` and `P₁` with integral coefficients. The values at the halving points carry the argument: there `θ[v_i]` and `ξ′(v_i)` are units, so the even and odd parts of the function separate, `P₁` first through `F(v_i) − F(−v_i)`, then `P₀`. The interpolation lemma needs the nodes `ξ(t_{i+1})` integral and pairwise distinct modulo the maximal ideal; the lemma gets both from lemmas about the nodes, which rest on `θ[t_{i+1}]` being a unit, so this proof does not argue them.

## Not opened
- The proofs of the unit lemmas, of interpolation and of integrality at a unit point.
- The definitions of the twisted translate, the hermitian form of `Λ`, `σ`, `℘`, and `ℂ_p`, beyond the words above.
