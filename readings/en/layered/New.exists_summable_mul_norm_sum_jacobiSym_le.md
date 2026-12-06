## What this proof uses
- Standing assumptions: a parity `j ∈ {0, 1}`, the weight `w(z) = z^j e^(−π z²)` and a real `δ > 0`; for a whole number `q ≥ 1`, `q°` is its odd part and `(−v/q°)` the Jacobi symbol. {lean New.exists_summable_mul_norm_sum_jacobiSym_le} {lean New.gaussianMonomial}
- Size of Jacobi symbols (`norm_jacobiSym_le_one`): every Jacobi symbol has absolute value at most `1`. {lean New.norm_jacobiSym_le_one}
- The weight bound (`exists_mul_abs_gaussianMonomial_mul_le`): for a real `A > 0` there is `C > 0` with `u |w(n u)| |w(n′ u)| ≤ C u^(1 − 2A) (n n′)^(−A)` for every real `u > 0` and all whole numbers `n`, `n′ ≥ 1`. {lean New.exists_mul_abs_gaussianMonomial_mul_le}
- Square pairs (`exists_summable_ge_of_isSquare_ordCompl`): for a real `σ > 1/2` there is a summable `W ≥ 0` on pairs `(n, n′)` of whole numbers `≥ 1` with `(n n′)^(−σ) ≤ W(n, n′)` whenever `(n n′)°` is a square. {lean New.exists_summable_ge_of_isSquare_ordCompl}
- Pólya–Vinogradov (`norm_sum_jacobiSym_ordCompl_le`): if `q ≥ 1` and `q°` is not a square, then for every whole number `X`, `|Σ_{0 < v ≤ X} (−v/q°)| ≤ 2 (1 + 2/δ) q^(1/2 + δ/2)`. {lean New.norm_sum_jacobiSym_ordCompl_le}

## Proof
1. Take `C₁` from the weight bound with `A = 1/2 + δ`, `C₂` with `A = 3/2 + δ`, and `W` from square pairs with `σ = 1/2 + δ`. {lean lines 488-493}
2. Let `C₃ = 2 (1 + 2/δ) C₂` and `K(n, n′) = C₁ W(n, n′) + C₃ n^(−1 − δ/2) n′^(−1 − δ/2)`. `K` is summable, as `W` is and `n^(−1 − δ/2)` is summable over `n ≥ 1`. {lean lines 494-499}
3. Fix `T > 0`, `u ≥ 1/T` and `n`, `n′ ≥ 1`, so `u > 0`; let `Σ_v` run over the whole numbers `v` with `0 < v ≤ T²`. We split on whether `(n n′)°` is a square. {lean lines 500-502}
4. If it is, each Jacobi symbol has size at most `1`, so `|Σ_v (−v/(n n′)°)| ≤ ⌊T²⌋ ≤ T²`. {lean lines 503-506}
5. Then the weight bound with `A = 1/2 + δ` and `(n n′)^(−1/2 − δ) ≤ W(n, n′)` bound the left side by `C₁ W(n, n′) T² u^(−2δ)`, which is at most `K(n, n′) T² u^(−2δ)`. {lean lines 507-511}
6. If it is not, then `u^(−2) ≤ T²`, as `u ≥ 1/T`. {lean lines 512-514}
7. The weight bound with `A = 3/2 + δ` and Pólya–Vinogradov for `q = n n′` bound the left side by `C₂ u^(−2 − 2δ) (n n′)^(−3/2 − δ) · 2 (1 + 2/δ) (n n′)^(1/2 + δ/2)`, which is `C₃ (n n′)^(−1 − δ/2) u^(−2) u^(−2δ)`. {lean lines 515-522}
8. With `u^(−2) ≤ T²`, this is at most `C₃ n^(−1 − δ/2) n′^(−1 − δ/2) T² u^(−2δ)`, so at most `K(n, n′) T² u^(−2δ)`. {lean lines 523-526}

## About this proof
This bounds one term of the expanded square in `sum_sq_thetaSeries_jacobiSym_le`, the term of the pair `(n, n′)`. When `(n n′)°` is a square, that is `n n′` is a square or twice a square, the proof uses no cancellation among the Jacobi symbols and bounds their sum by `T²`; the weight's decay leaves `(n n′)^(−1/2 − δ)`, and these pairs are sparse enough (square pairs, whose proof is not opened here) that it is summable over them for every `δ > 0`. Otherwise Pólya–Vinogradov bounds the sum by a power of `n n′` with no `T` in it; a stronger use of the weight's decay leaves `(n n′)^(−1 − δ/2)`, summable over all pairs, and the spare factor `u^(−2)`, at most `T²`, supplies the `T²`.

## Not opened
- The proofs of the weight bound, square pairs and Pólya–Vinogradov form.
- From Mathlib: the summability of `n^(−s)` over `n ≥ 1` for `s > 1`, of the products of two summable families over `n` and over `n′`, and of sums and constant multiples of summable families; `⌊T²⌋ ≤ T²`.
