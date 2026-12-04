## What this proof uses
- Standing assumptions: a CM lattice `C` for a prime `d ≡ 7 mod 8`; a prime `p` with `ℂ_p`, its norm `‖·‖` and its valuation `v`, `‖·‖ = p^(−v(·))`, and a `p`-adic place, a ring map `ιₚ : ℂ → ℂ_p`; a natural number `n`. {lean New.CMLattice.katz_divisibility_limit}
- Integral series: with `y` the coordinate of `C`, expanded as a Taylor series whose coefficients `ιₚ` carries to `ℂ_p`, `𝒪[[y]]` is the ring of the series `G(y)`, `G` a power series over the integers of `ℂ_p`. For `g` in `𝒪[[y]]`, `g_n` is its `n`-th Taylor coefficient, and `n! g_n` its `n`-th derivative at `0`. {lean New.CMLattice.integralSeriesRing}
- Greatest norms (2.5.6, 2.5.8): `c_n` is the supremum of `‖n! g_n‖` over `g` in `𝒪[[y]]`, and some `g` in `𝒪[[y]]` attains it. {lean New.CMLattice.maxDerivNorm} {lean New.CMLattice.exists_norm_deriv_eq_maxDerivNorm}
- The sequence `c` (2.5.10, 2.5.12, 2.5.13, 2.5.16): `0 ≤ c_n ≤ 1`, `c_0 = 1`, and `c_(m+n) ≤ c_m c_n`. {lean New.CMLattice.maxDerivNorm_nonneg} {lean New.CMLattice.maxDerivNorm_le_one} {lean New.CMLattice.maxDerivNorm_zero} {lean New.CMLattice.maxDerivNorm_add_le}
- The rate `γ_p`: it is `0`, `p/(p² − 1)` or `1/(2p − 2)` when `p` is split, inert or ramified in `ℚ(√−d)`; in particular `γ_p ≥ 0`. {lean New.gammaPrime} {lean New.gammaPrime_nonneg}
- The prime norm: `q_p`, the norm of a prime of `ℚ(√−d)` above `p`, is greater than `1`. {lean New.primeNorm} {lean New.one_lt_primeNorm}
- At the powers of `q_p` (2.5.19): if `k` is a power of `q_p`, then `c_k ≥ p^(−(k − 1)γ_p)`. {lean New.CMLattice.pow_le_maxDerivNorm_of_eq_primeNorm_pow}
- Fekete's lemma (2.5.2): let `0 < b ≤ 1` and let `c` be a sequence in `[0, 1]` with `c_0 = 1` and `c_(m+n) ≤ c_m c_n`. If `b^k ≤ c_k` for arbitrarily large `k`, then `b^n ≤ c_n` for every `n`. {lean New.pow_le_of_submultiplicative}

## Proof
1. `p > 1`. {lean lines 332-332}
2. Let `b = p^(−γ_p)`. Then `b > 0`, and `b ≤ 1` since `γ_p ≥ 0`. {lean lines 333-338}
3. For every `s` there is `k ≥ s` with `b^k ≤ c_k`: take `k = q_p^s`, which is greater than `s` as `q_p > 1`; then `b^k ≤ b^(k−1) ≤ c_k` by 2.5.19 and `b ≤ 1`. {lean lines 339-344}
4. By Fekete's lemma (2.5.2) and the properties of `c`, `b^n ≤ c_n`. {lean lines 345-347}
5. Take `g` in `𝒪[[y]]` with `‖n! g_n‖ = c_n` (2.5.8). Then `b^n ≤ ‖n! g_n‖`, and `b^n = p^(−n γ_p)`. {lean lines 348-350}

## About this proof
Katz's divisibility bounds how divisible the derivatives of integral series in `y` can be; this lemma says the rate `γ_p` cannot be improved. The greatest norm `c_n` of an `n`-th derivative is submultiplicative in `n`, and at a power `k` of `q_p` it is at least `p^(−(k − 1)γ_p)` (2.5.19). Fekete's lemma carries these bounds at arbitrarily large `k` to every `n`. In valuations: some `g` in `𝒪[[y]]` has `v(n! g_n) ≤ n γ_p`. Its user, 2.5.54 (`leastValLE_of_unit_coefficients`), carries this limit to products over six copies.

## Not opened
- The proofs of 2.5.2, 2.5.8, 2.5.10, 2.5.12, 2.5.13, 2.5.16 and 2.5.19.
- The definitions of the CM lattice, its coordinate `y`, the prime norm and `γ_p`, beyond the words above.
