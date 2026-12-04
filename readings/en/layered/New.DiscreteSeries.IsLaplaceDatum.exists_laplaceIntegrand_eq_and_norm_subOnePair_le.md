## What this proof uses
- Standing assumptions: finite index sets `n`, `m` and `X`; signs `ε` on `n`, `η` on `m`, and the unitary groups `U(ε)`, `U(η)`; doubled Harish-Chandra parameters `l` for `U(ε)`, `k` for `U(η)`; a group `S`; a homomorphism `π : S → U(ε) × U(η)`, `π(s) = (g, g′)`; a function `φ` on `S`. {lean New.DiscreteSeries.IsLaplaceDatum}
- The hypotheses (8.1.6): `(π, φ)` is a Laplace datum for a real `B ≥ 1` and placements of `X` in `n` and `m`; `r` is real with `0 < r ≤ 1/6`; at `s`, the noncompact parts `y`, `y′` of `g`, `g′` have `‖y‖² + ‖y′‖² ≤ r²` in the Frobenius norm. {lean New.DiscreteSeries.IsLaplaceDatum}
- Laplace's integrand (8.1.5): `θ(s) = c_l(g) · conj(c_k(g′)) · exp(−φ(s))`, with `c_l`, `c_k` the discrete series coefficients of `l` and `k`. {lean New.HCParam.laplaceIntegrand} {lean New.HCParam.dsCoeff}
- The conclusion (8.1.43): `θ(s) = θ(s′)` for some `s′` at which both components of `π(s′) − 1` have Frobenius norm at most `4 r`. {lean New.DiscreteSeries.IsLaplaceDatum.exists_laplaceIntegrand_eq_and_norm_subOnePair_le} {lean New.DiscreteSeries.subOnePair}
- A Laplace datum (8.1.6, 8.1.2): `l` is steep for `B`; `φ(s)` is the difference of the phases `tr(μ Y) − tr(μ′ Y′)` at `(Y, Y′) = π(s) − 1`, with `μ`, `μ′` the weights of the lowest `K`-types (`K` maximal compact), and `φ` is additive and purely imaginary; the traces of `Y`, `Y′` agree; `μ′` is as on the next line; and the image of `π` contains a diagonal copy of `U(X)`. {lean New.DiscreteSeries.IsLaplaceDatum} {lean New.HCParam.phase}
- Steep (8.1.2): on the copy of `X` in `n` the sign `ε` is `+1` and `μ` is `0`; on the other indices the signs alternate and `μ` decreases strictly within `[−3B, −B]`. {lean New.DiscreteSeries.IsSteep}
- Its conditions on `μ′`: on the copy of `X` in `m` the sign `η` is `+1` and `μ′` is `0`; `μ′ ≥ 0` everywhere; and `μ′ ≤ 3B` at every index whose sign differs from that of some other index. {lean New.DiscreteSeries.IsLaplaceDatum}
- The noncompact part (8.1.7): for signs `ε`, the noncompact part of a matrix keeps its entries at pairs of indices of opposite signs and is zero elsewhere. {lean New.DiscreteSeries.noncompactPart}
- Rows and columns off `X`: for a Laplace datum with `B ≥ 1`, the rows of `g − 1` off `X` have squared Frobenius norm at most `6 (‖y‖² + ‖y′‖²)`, and so do its columns off `X`. {lean New.DiscreteSeries.IsLaplaceDatum.norm_intDiagonal_mul_subOnePair_sq_le} {lean New.DiscreteSeries.IsLaplaceDatum.norm_subOnePair_mul_intDiagonal_sq_le} {lean New.DiscreteSeries.offBlockIndicator}
- The block on `X`: if the sign is `+1` on `X`, the block `q` of `g` on `X` has `‖qᴴ q − 1‖` at most the squared norm of the rows of `g − 1` off `X`. {lean New.DiscreteSeries.norm_onBlock_gram_sub_one_le} {lean New.DiscreteSeries.onBlock}
- Splitting the norm: for a matrix `A`, `‖A‖²` is at most the sum of the squared norms of its rows off `X`, of its columns off `X` and of its block on `X`. {lean New.DiscreteSeries.norm_sq_le_rows_add_columns_add_block}
- Turning the block: for a Laplace datum, a unitary `u` on `X` and any `s`, some `s′` has `θ(s′) = θ(s)`, the same norms of both noncompact parts, and block of its first component on `X` equal to `u` times that at `s`. {lean New.DiscreteSeries.IsLaplaceDatum.exists_laplaceIntegrand_eq_and_onBlock_eq}
- Polar decomposition: an invertible matrix is `w z` with `w` unitary and `z` positive semidefinite, and such a `z` has `‖z − 1‖ ≤ ‖z² − 1‖`. {lean New.DiscreteSeries.exists_unitary_mul_posSemidef} {lean New.DiscreteSeries.norm_sub_one_le_norm_mul_self_sub_one}
- The second component: as the traces of `g − 1` and `g′ − 1` agree, `‖g′ − 1‖² = ‖g − 1‖² − 2 ‖y‖² + 2 ‖y′‖²`. {lean New.DiscreteSeries.IsLaplaceDatum.norm_snd_sq}
- Invertibility, from Mathlib: `1 − A` is invertible when `‖A‖ < 1`, and if `qᴴ q` is invertible then so is `q`. {lean isUnit_one_sub_of_norm_lt_one} {lean isUnit_of_mul_isUnit_right}

## Proof
1. Let `q` be the block of `g` on `X`. By the bounds on the block and on the rows, `‖qᴴ q − 1‖ ≤ 6 r² ≤ r < 1`, as `r ≤ 1/6`, so `qᴴ q` and then `q` are invertible. {lean lines 671-684}
2. By polar decomposition `q = w z`, so `qᴴ q = z²` and `‖z − 1‖ ≤ r`. Turning the block by `w⁻¹` gives `s′` with `θ(s′) = θ(s)` and the same noncompact norms, at which the first component of `π(s′) − 1` has block `z − 1` on `X`. {lean lines 685-704}
3. At `s′` its rows and columns off `X` add at most `6 r²` each and its block at most `r²`, so its squared norm is at most `13 r² ≤ (4 r)²`. By the trace identity, dropping `−2‖y‖²` and with `‖y′‖² ≤ r²`, the second has squared norm at most `13 r² + 2 r² = 15 r² ≤ (4 r)²`. {lean lines 705-714}

## About this proof
This is localization (8.1.43), the step of Laplace's method that turns "`π(s)` is near the maximal compact subgroups" into "`π(s′)` is near the identity" at a point with the same value. Small noncompact parts force the rows and columns of `g − 1` off `X` to be small, through the weight bounds of the datum, so only the block of `g` on `X` can be far from `1`. That block is nearly unitary, and the copy of `U(X)` in the image of `π` turns it into its positive part, which is close to `1`, without changing `θ` or the norms of the noncompact parts. Its user is the cone (8.1.224).

## Not opened
- The proofs of the bounds on the rows, the columns and the block, of the splitting of the norm, and of turning the block.
- Polar decomposition and the two facts from Mathlib.
- The discrete series coefficients, the lowest `K`-types and steep parameters, beyond the words above.
