## What this proof uses
- Standing assumptions: signs `ε` (each `±1`) on a finite set of `n` indices; labels `o` that are distinct and put every index of sign `1` before every index of sign `−1`; an integer vector `l = 2λ` and a natural `h`; `g` ranges over the unitary group `U(diag ε)`. {lean New.dsCoeff_eq_holMinors_lowestKType} {lean New.IsPosFirstOrder}
- Parameters with a gap: `l` has gap `h` when its entries are distinct, each has the parity of `n − 1`, and `|l_i − l_j| ≥ 2h` when `ε_i ≠ ε_j`. {lean New.HCParam.HasGap}
- The lowest `K`-type (`lowestKType`): `Λ = ⌊(l + 2ρ(l))/2⌋ − 2ρ_c(l)`, with `2ρ(l)_i = #{j : l_j < l_i} − #{j : l_i < l_j}` and `2ρ_c(l)` the same count over the `j` with `ε_j = ε_i`. {lean New.HCParam.lowestKType} {lean New.twoRho}
- `K`-dominance (`IsKDominant`): `w` is `K`-dominant for `o` when `w_j ≤ w_i` whenever `ε_i = ε_j` and `o_i < o_j`.
- Flensted-Jensen's integral (`flenstedJensen`): for matrices `A`, `z`, the normalised integral `F_l(A, z)` over the maximal compact subgroup `K`, whose integrand has denominator the product of principal minors of weight `−⌊(l + 2ρ(l))/2⌋` at `kᴴ z k`. {lean New.HCParam.flenstedJensen}
- The two sides (`dsCoeff`, `holMinors`): the coefficient at `g` is `F_l(A_g, A_g⁻¹ g)`, with `A_g` the block diagonal part of `g` for the signs `ε`; `holMinors ε w b = m_{w+c}(b)/m_c(b)` with `m` the products of principal minors and `c_i = 2 Σ_j |w_j|` when `ε_i = 1`, else `0`. {lean New.HCParam.dsCoeff} {lean New.holMinors} {lean New.USign}
- Analyticity (`analyticAt_dsCoeff`, `analyticAt_holMinors`, `eq_of_analyticAt_of_eventually_eq`): both sides are analytic at each point of `U(diag ε)`, and two functions analytic on the group that agree near `1` in it agree at every point of the group. {lean New.HCParam.analyticAt_dsCoeff} {lean New.analyticAt_holMinors} {lean New.USign.eq_of_analyticAt_of_eventually_eq}
- Dominance of `Λ` (`isKDominant_lowestKType_of_order`): if `l` has some gap and `l_j < l_i` whenever `ε_i = ε_j` and `o_i < o_j`, then `Λ` is `K`-dominant for `o`. {lean New.HCParam.HasGap.isKDominant_lowestKType_of_order}
- Accretive matrices: `z` is accretive when `z + zᴴ` is positive definite; `1` is accretive, the accretive matrices form a neighbourhood of each accretive matrix, and an accretive matrix is invertible. {lean Matrix.PosDef.isAccretive} {lean Matrix.IsAccretive.setOf_mem_nhds} {lean Matrix.IsAccretive.det_ne_zero}
- Factoring near `1` (`eventually_exists_eq_corner_mul_mul_corner`): for a neighbourhood `P` of `1`, each matrix `g` near `1` is `Y′ A Y` with `A` block diagonal and in `P`, `Y − 1` in the upper right block (rows of sign `1`, columns of sign `−1`) and `Y′ − 1` in the lower left block. {lean New.eventually_exists_eq_corner_mul_mul_corner}
- The block diagonal case (`eventually_flenstedJensen_eq_holMinors_of_mem_blockDiagAlg`): under the order hypotheses on `o` and on `l` within the blocks, and a gap, `F_l(1, A) = holMinors ε Λ A` for block diagonal `A` near `1`. {lean New.eventually_flenstedJensen_eq_holMinors_of_mem_blockDiagAlg}
- Unipotent corners (`isBorelMatrix_and_diagChar_eq_one`): if `Y − 1` lies in the corner block with rows of sign `s` and columns of sign `−s`, and the injective `o` puts the signs `s` before `−s`, then `Y` is invertible and upper triangular for `o`, and `∏_i Y_ii^(w_i) = 1` for every `w`. {lean New.IsInCornerBlock.isBorelMatrix_and_diagChar_eq_one}
- The coefficient as an integral (`dsCoeff_eq_flenstedJensen`): for `l` with some gap, `g` in `U(diag ε)` and block diagonal `A` with `A⁻¹ g` accretive, the coefficient at `g` is `F_l(A, A⁻¹ g)`. {lean New.dsCoeff_eq_flenstedJensen}
- Removing the corners (`flenstedJensen_corner_mul_mul_corner`): if `l` has some gap and `l_i < l_j` whenever `ε_i = 1` and `ε_j = −1`, then `F_l(1, Y′ A Y) = F_l(1, A)` for invertible `A` and corner factors `Y′`, `Y` as above. {lean New.flenstedJensen_corner_mul_mul_corner}
- Triangular factors (`holMinors_oppBorel_mul_mul_borel`): under the order hypothesis on `o`, for `K`-dominant `w`, invertible `y`, and `b′`, `b` invertible and lower, respectively upper, triangular for `o`, `holMinors ε w (b′ y b) = ∏_i b′_ii^(w_i) · ∏_i b_ii^(w_i) · holMinors ε w y`. {lean New.holMinors_oppBorel_mul_mul_borel}

## Proof
1. Both sides are analytic on `U(diag ε)`, so it is enough that they agree near `1` in the group. {lean lines 602-604}
2. `Λ` is `K`-dominant for `o`, by the gap and the order of `l` within the blocks. {lean lines 605-605}
3. The accretive matrices form a neighbourhood of `1`, and the inclusion of the group is continuous at `1`. {lean lines 606-608}
4. So every `g` near `1` in the group is accretive and factors as `g = Y′ A Y` with corner factors `Y′`, `Y` and a block diagonal accretive `A` with `F_l(1, A) = holMinors ε Λ A`. Fix such a `g` and factors. {lean lines 609-615}
5. In the order `o`, `Y′` is lower and `Y` upper unipotent: both are invertible and triangular, with every diagonal character equal to `1`. {lean lines 616-621}
6. Then, `g` being accretive, the integral formula with the block diagonal factor `1` shows that the coefficient at `g` is `F_l(1, g) = F_l(1, Y′ A Y)`. This is `F_l(1, A)` by removing the corners, as `l` is lower at the signs `1`. {lean lines 622-625}
7. `F_l(1, A) = holMinors ε Λ A` by the choice of `A`. By the triangular factors, with `Λ` `K`-dominant and the diagonal characters `1`, `holMinors ε Λ A = holMinors ε Λ (Y′ A Y)`, and `Y′ A Y = g`. {lean lines 626-629}

## About this proof
Both sides are analytic on the unitary group, so the identity is local at `1`. Near `1` a group element is accretive and factors as `Y′ A Y`, with a block diagonal middle `A` and unipotent corners. The corners leave Flensted-Jensen's integral unchanged, because `l` puts the signs `1` below the signs `−1`; they change the model function only by diagonal characters, which are `1`. On the block diagonal middle the two sides agree by the block diagonal case. Its user is `dsCoeff_eq_holMinors`, the holomorphic chamber (`l = 2w + 2ρ`), where `Λ = w`.

## Not opened
- The proofs of the block diagonal case, of removing the corners, of the factoring near `1` and of the integral formula.
- The definitions of the maximal compact subgroup, the block diagonal part and the principal minors, beyond the words above.
