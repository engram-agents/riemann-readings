## What this proof uses
- Standing assumptions: a prime `ℓ`; `ℤ̄_ℓ` the integral elements of `ℚ̄_ℓ`, with the valuation `v` on `ℤ̄_ℓ`, `v(ℓ) = 1` and `v(0) = ∞`; a finite index set `ι`, polynomials `P_i` over `ℤ̄_ℓ` in variables indexed by `σ`, points `u_i` in `ℤ̄_ℓ^σ` and a coordinate `j`; `ρ ≥ 0` rational, `h₀` natural, and reals `B, δ ≥ 0`. {lean New.Selmer.exists_ellVal_eval_update_le_add} {lean New.intQpBar} {lean New.ellVal}
- The radii (7.4.262, 7.4.269, 7.4.270): `ρ_h = 1/φ(ℓ^h)`, with `φ` Euler's totient, and `H` is the set of `h` with `1 ≤ h ≤ h₀` and `ρ_h ≤ ρ`. {lean New.Selmer.rootRadius} {lean New.Selmer.radiusExponents} {lean New.Selmer.mem_radiusExponents}
- One free coordinate (7.4.285, 7.4.286): `g_i` is the polynomial in one variable `Y` obtained from `P_i` at `u_i` with `Y` in place of the coordinate `j`; its value at `y` is `P_i` at `u_i` with its coordinate `j` replaced by `y`. {lean New.Selmer.freeCoordinate} {lean New.Selmer.eval_freeCoordinate}
- The Gauss valuation: for `g = ∑ c_n Y^n` over `ℤ̄_ℓ` and rational `r ≥ 0`, `v_r(g) = inf_n (v(c_n) + r n)` in `[0, ∞]`. It is additive on finite products, grows with `r`, and `v(g(y)) ≥ v_r(g)` for `y ∈ ℤ̄_ℓ` with `v(y) ≥ r`; `v` is additive on finite products. {lean New.Selmer.gaussVal} {lean New.Selmer.gaussVal_prod} {lean New.Selmer.gaussVal_mono} {lean New.Selmer.gaussVal_le_eval} {lean New.Selmer.ellVal_prod}
- The case of one variable (7.4.283): if `δ < 1`, `B < δ ∑_{h ∈ H} 1/(h + 1)` and `v_ρ(g) ≤ B`, then for some `h ∈ H` and some primitive `ℓ^h`-th root of unity `ζ`, `v(g(ζ − 1)) ≤ v_{ρ_h}(g) + δ`. {lean New.Selmer.exists_rootOfUnity_eval_le_gaussVal_add}
- Roots of unity (7.4.265): for `h ≥ 1` and a primitive `ℓ^h`-th root of unity `ζ`, `v(ζ − 1) = ρ_h`. {lean New.Selmer.ellVal_sub_one_eq_rootRadius}
- Splitting a sum (7.4.284): if `w_i ≤ s_i` in `[0, ∞]` for every `i`, `∑ w_i` is finite and `∑ s_i ≤ ∑ w_i + δ`, then `s_i ≤ w_i + δ` for each `i`. {lean New.Selmer.le_add_of_sum_le_sum_add}

## Proof
1. Let `g_i` be `P_i` at `u_i` with the coordinate `j` free, so that `g_i(y)` is `P_i` at `u_i` with `u_i j` replaced by `y`. {lean lines 388-391}
2. As `v(u_i j) ≥ ρ`, `v_ρ(g_i) ≤ v(P_i(u_i))`; summing over `i`, as `v_ρ` is additive on products, `v_ρ(∏ g_i) ≤ ∑ v(P_i(u_i)) ≤ B`. {lean lines 392-395}
3. The case of one variable, applied to `∏ g_i`, gives `h ∈ H` and a primitive `ℓ^h`-th root of unity `ζ` with `v((∏ g_i)(ζ − 1)) ≤ v_{ρ_h}(∏ g_i) + δ`. So `1 ≤ h ≤ h₀`, `ρ_h ≤ ρ` and `v(ζ − 1) = ρ_h`. {lean lines 396-402}
4. As `ρ_h ≤ ρ`, `v_{ρ_h}(g_i) ≤ v_ρ(g_i) ≤ v(P_i(u_i))` for each `i`, and so also for the sums. {lean lines 403-407}
5. By additivity of `v` and of `v_{ρ_h}`, `∑ v(g_i(ζ − 1)) ≤ ∑ v_{ρ_h}(g_i) + δ`. {lean lines 408-410}
6. As `v(ζ − 1) = ρ_h`, each `v(g_i(ζ − 1)) ≥ v_{ρ_h}(g_i)`, and `∑ v_{ρ_h}(g_i) ≤ ∑ v(P_i(u_i)) ≤ B` by step 4, so it is finite; splitting the sum gives `v(g_i(ζ − 1)) ≤ v_{ρ_h}(g_i) + δ` for each `i`. {lean lines 411-413}
7. As `ℓ^h` divides `ℓ^(h₀)`, `ζ^(ℓ^(h₀)) = 1`, and `v(ζ − 1) = ρ_h ≤ ρ`. With step 4, steps 5 and 6 give both bounds for the new points. {lean lines 414-418}

## About this proof
The lemma moves one coordinate: it is the case of one variable (7.4.283) applied to the product of the one-variable polynomials `g_i`, where the Gauss valuation turns the product into a sum. The total grows by at most `δ`, and no term can fall below its Gauss valuation, so each single term also grows by at most `δ`. The new coordinate has `v(ζ − 1) ≤ ρ`, where the old one had `v(u_i j) ≥ ρ`. Its user, 7.4.288, moves each coordinate of a finite set once, one at a time.

## Not opened
- The proofs of the case of one variable (7.4.283), of `v(ζ − 1) = ρ_h` (7.4.265), of splitting a sum (7.4.284) and of the properties of the Gauss valuation.
- The definitions of `ℤ̄_ℓ`, `v` and `freeCoordinate`, beyond the words above.
