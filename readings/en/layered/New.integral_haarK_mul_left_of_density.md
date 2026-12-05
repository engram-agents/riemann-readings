## What this proof uses
- Standing assumptions: a finite index set `n` and signs `ε_i = ±1`, with `n₊`, `n₋` the indices of sign `1` and `−1`; `K_ℂ`, the invertible matrices whose entries vanish at indices of different sign; `K`, its unitary matrices, with the Haar measure of mass one. {lean New.integral_haarK_mul_left_of_density} {lean New.blockDiagAlg} {lean New.maxCompactU} {lean New.haarK} {lean New.PosIndex} {lean New.NegIndex}
- Triangular matrices and their characters: `b` is triangular for an order `o` if it is invertible and `b_ij = 0` whenever `o_j < o_i`; `χ_w(b) = ∏_i b_ii^(w_i)`; for a relation `r`, `2ρ(l, r)_i = #{j : r(i, j), l_j < l_i} − #{j : r(i, j), l_i < l_j}`. {lean New.IsBorelMatrix} {lean New.diagChar} {lean New.twoRho}
- Densities on flags: `F` is a density for `o` if `F(y b) = |χ_(2ρ)(b)|² F(y)` for invertible `y` and `b` triangular for `o`, with `2ρ = 2ρ(o, all)`. {lean New.IsFlagDensity}
- Invariance over `U(n)` (`integral_unitary_mul_left_of_density`): for any finite index set, `o` injective and `F` a density for `o`, continuous on invertible matrices, `∫ F(x k) dk = ∫ F(k) dk` over `U(n)` for every invertible `x`. {lean New.integral_unitary_mul_left_of_density}
- Blocks: `[a, c]` has the block `a` on `n₊` and `c` on `n₋`; `[a, c][a′, c′] = [a a′, c c′]`, `det [a, c] = det a det c`, `[1, 1] = 1`; every block diagonal matrix is some `[a, c]`; triangularity and `χ_w` go block by block. {lean New.signBlocks} {lean New.signBlocks_mul} {lean New.det_signBlocks} {lean New.signBlocks_one} {lean New.exists_eq_signBlocks} {lean New.isBorelMatrix_signBlocks} {lean New.diagChar_signBlocks}
- Fubini on `K`: `(u, v) ↦ [u, v]` carries the product of the Haar measures of mass one on `U(n₊)`, `U(n₋)` to that of `K`, so for continuous `φ`, `∫_K φ = ∫_(U(n₊)) ∫_(U(n₋)) φ([u, v]) dv du`. {lean New.integral_haarK_eq_integral_signBlocksHom} {lean New.measurePreserving_signBlocksHom} {lean New.signBlocksHom}
- Compact roots on a block (`twoRho_subtype`): on the indices of one sign, `−2ρ_c = −2ρ(l, ε_i = ε_j)` is the `2ρ` of all roots of the block for the order `−l`. {lean New.twoRho_subtype}

## Proof
1. For invertible `y` on `n₊` and `z` on `n₋` let `f(y, z) = F([y, z])`; `[y, z]` lies in `K_ℂ`, so `f` is continuous, and `−l` is injective. {lean lines 738-750}
2. By the compact roots on each block, the law for `F` on blocks reads `F([y s, z t]) = |χ_(2ρ)(s) χ_(2ρ)(t)|² f(y, z)` for `s`, `t` triangular for `−l` on their blocks. {lean lines 752-760}
3. So `f(·, z)` and `f(y, ·)` are densities for `−l`, and the invariance over `U(n₊)` and over `U(n₋)` gives `∫ f(y u, z) du = ∫ f(u, z) du` and `∫ f(y, z v) dv = ∫ f(y, v) dv`. {lean lines 761-772}
4. By Fubini on `K`, `∫_K F([y, z] k) dk = ∫_(U(n₊)) ∫_(U(n₋)) f(y u, z v) dv du`, and as `f` is continuous on a compact set the two integrals may be swapped. {lean lines 773-784}
5. Write `x = [y, z]`, with `y`, `z` invertible as `det x = det y det z ≠ 0`. By steps 4 and 3 (in `v`, then in `u` between a swap and the swap back) the integral is `∫∫ f(u, v)`, which is `∫_K F(k) dk` by step 4 at `y = z = 1`. {lean lines 785-791}

## About this proof
This lemma says that integrating over `K` a function with the transformation law of a density under the triangular part of `K_ℂ` gives a left `K_ℂ`-invariant result. Classically this comes from the Iwasawa decomposition `K_ℂ = K B_K` and the Haar measure of `K_ℂ`. Here it is proved one block at a time: `K` is `U(n₊) × U(n₋)`, the law splits into one law per block, and each block is the case of a single unitary group, the invariance over `U(n)`. Its user, `splittingIntegral_mul_conjTranspose_mul`, applies it to the splitting integrand to show that the splitting integral `I` is unchanged when its first argument is multiplied on the right by an invertible block diagonal matrix and its second on the left by that matrix's conjugate transpose, under that lemma's gap and accretivity conditions.

## Not opened
- The proofs of the invariance over `U(n)`, of Fubini on `K` and of the compact roots on a block.
- The definitions of the unitary groups and of their Haar measures, beyond the words above.
