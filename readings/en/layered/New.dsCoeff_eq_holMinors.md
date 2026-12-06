## What this proof uses
- Standing assumptions: signs `ε` (each `±1`) on a finite nonempty set of `n` indices; labels `o` that are distinct and put every index of sign `1` before every index of sign `−1`; naturals `A` and `γ` with `γ > 500 n³ + A + n + 1`; an integer vector `w`. {lean New.dsCoeff_eq_holMinors} {lean New.IsPosFirstOrder}
- The conditions on `w`: it is `K`-dominant for `o` (`w_j ≤ w_i` when `ε_i = ε_j` and `o_i < o_j`) and has holomorphic gap `γ` (`w_i + γ ≤ w_j` when `ε_i = 1` and `ε_j = −1`). {lean New.HasHolGap}
- Root sums (`twoRho`): for an integer vector `v`, `2ρ(v)_i` is the number of `j` with `v_j < v_i` minus the number with `v_i < v_j`, the sum of the roots positive for `v`; `2ρ_c(v)` and `2ρ_nc(v)` count only the `j` with `ε_j = ε_i`, respectively `ε_j ≠ ε_i`. {lean New.twoRho}
- Parameters with a gap: `l = 2λ` is a Harish-Chandra parameter for `ε` with gap `h` when its entries are distinct, each has the parity of `n − 1`, and `|l_i − l_j| ≥ 2h` when `ε_i ≠ ε_j`; the large gap is `h = 500 n³ + A`. {lean New.HCParam.HasGap} {lean New.gapThreshold}
- The lowest `K`-type (`lowestKType`): `Λ = (l + 2ρ(l))/2 − 2ρ_c(l)`, with `2ρ_c` as above; for `l = 2λ` it is the highest weight of the lowest `K`-type. {lean New.HCParam.lowestKType}
- The two sides: the discrete-series coefficient `l.dsCoeff`, the normalised integral of Flensted-Jensen, on the unitary group `U(diag ε)`; and `holMinors ε w`, the quotient `m_{w+c}/m_c` of products of principal minors, with `c_i = 2 Σ_j |w_j|` where `ε_i = 1` and `0` elsewhere. {lean New.HCParam.dsCoeff} {lean New.holMinors} {lean New.USign}
- Twice the lowest `K`-type (`two_mul_lowestKType`): for `l` with some gap, `2Λ = l + 2ρ_nc(l) − 2ρ_c(l)`. {lean New.two_mul_lowestKType}
- Counting (`card_lt_add_card_gt_add_one`): for a vector `v` with distinct entries, the number of `j` with `v_j < v_i`, plus the number with `v_i < v_j`, plus one, is `n`. {lean New.card_lt_add_card_gt_add_one}
- The order of `2ρ` (`twoRho_lt_twoRho`): if `v_a < v_b`, then `2ρ(v)_a < 2ρ(v)_b`. {lean New.twoRho_lt_twoRho}
- The coefficient at the lowest `K`-type (`dsCoeff_eq_holMinors_lowestKType`): if `o` puts the signs `1` first, and a parameter `l` with some gap decreases along `o` within each block of equal signs and has its entries at the signs `1` below those at the signs `−1`, then `l.dsCoeff g = holMinors ε Λ g` for every `g` in `U(diag ε)`. {lean New.dsCoeff_eq_holMinors_lowestKType}

## Proof
1. Let `l = 2w + 2ρ(−o)`; the labels `o` are distinct, and `l_a = 2w_a + #{j : o_a < o_j} − #{j : o_j < o_a}`. {lean lines 648-652}
2. From here on only this formula for `l` is used. {lean lines 653-654}
3. Within a block of equal signs, `o_a < o_b` gives `l_b < l_a`: the count in `l` is `−2ρ(o)`, which strictly decreases along `o`, and `w_b ≤ w_a` by dominance. {lean lines 655-659}
4. Across the blocks, `o_a < o_b` means `ε_a = 1` and `ε_b = −1`, and then `l_b − l_a ≥ 2(γ − n)`: `w_b − w_a ≥ γ` by the holomorphic gap, and each of the two counts in `l` is less than `n`. {lean lines 660-666}
5. Hence `l_a < l_b` whenever `ε_a = 1` and `ε_b = −1`, since then `o_a < o_b`, and `γ > n` by the bound on `γ`. {lean lines 667-668}
6. So `l` has gap `500 n³ + A`: its entries are distinct by steps 3 and 4, `l_a + n − 1` is even as the two counts add up to `n − 1`, and entries of different signs are at least `2(γ − n) ≥ 2(500 n³ + A)` apart by the bound on `γ`. {lean lines 669-680}
7. For each `i`, `#{j : o_i < o_j} − #{j : o_j < o_i} + 2ρ_nc(l)_i − 2ρ_c(l)_i = 0`, term by term: for `o_i < o_j`, `l_j < l_i` exactly when the signs are equal, by steps 3 and 4; `o_j < o_i` is symmetric, and `j = i` gives `0`. {lean lines 681-689}
8. So the lowest `K`-type of `l` is `w`: twice it is `l + 2ρ_nc(l) − 2ρ_c(l)`, as `l` has a gap (step 6), which is `2w` by step 7. {lean lines 690-692}
9. Part (a) is step 6, and part (b) is the coefficient at the lowest `K`-type, applied with steps 3 and 5 and rewritten by `Λ = w`. {lean lines 693-694}

## About this proof
In the holomorphic chamber the weight `w` is itself the lowest `K`-type of the parameter `l = 2w + 2ρ(−o)`, so the coefficient is the quotient of minors of weight `w`. The proof checks the orderings of `l` that the lemma at the lowest `K`-type needs: inside a block `l` decreases along `o`, and across the blocks it jumps up by at least `2(γ − n)`, which also gives the large gap. The same orderings make the root sums `2ρ_nc − 2ρ_c` cancel the summand `2ρ(−o)` of `l` term by term. Its user is 6.2.160 (`hasLargeGap_and_dsCoeff_eq_holMinors`).

## Not opened
- The proof of the coefficient at the lowest `K`-type.
- The definitions of the discrete-series coefficient and of the principal minors, beyond the words above.
