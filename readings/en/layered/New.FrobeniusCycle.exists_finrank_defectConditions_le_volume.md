## What this proof uses
- Standing assumptions: a Frobenius cycle `T` with `N ≥ 1` letters from a local ring `W` to a field `K` of characteristic `p`, with `P` a power of `p` and `q = P^N` elements in the residue field of `W`; forms in `k` variables in each letter, of degree `n` in each letter, on which `GL_k(W)` acts by linear substitution. {lean New.FrobeniusCycle} {lean New.FrobeniusCycle.P} {lean New.FrobeniusCycle.q} {lean New.FrobeniusCycle.polyAction}
- The hypotheses: indices `a`, `a′ = a + 1` below `k`, a degree `n` and a natural `t ≥ 2(k + 1)`. {lean New.FrobeniusCycle.exists_finrank_defectConditions_le_volume}
- The conclusion: some degrees `D(s) ∈ [1, n + 4 t P^(2a′)]`, one for each letter `s`, have `dim S` at most the index of `L ∩ I⁻` in `L` times the volume of `C₀ ∩ Σ(D)`, where `L` is the Levi subgroup with blocks `a′`, `k − a′`, `I⁻` the lower Iwahori subgroup and `S` the defect conditions with ideal `0` above `3t` along `(a, a′)`. {lean New.FrobeniusCycle.exists_finrank_defectConditions_le_volume} {lean New.levi} {lean New.parahoric} {lean New.twoBlock}
- Levi and Iwahori: `L` is the block diagonal matrices of `GL_k(W)` with blocks `a′`, `k − a′`; `I⁻` is the matrices whose `(i, j)` entry lies in the maximal ideal when `i < j`, lower triangular modulo it. {lean New.levi} {lean New.parahoric}
- Defect: the defect of a real vector `β`, indexed by `(b, s)`, at the letter `i` along a root `(b, b′)` is `β(v) + Σ_s ± P^((s − i) mod N) (β(b′, s) − β(b, s)) / (q − 1)`, with `+` at even `s`, and `v = (b′, i)` for even `i`, `v = (b, i)` for odd `i`. {lean New.FrobeniusCycle.defectWeight}
- Defect conditions: the forms whose translates by `L` have coefficient in an ideal at every exponent whose defect along `(a, a′)` at some letter exceeds the bound. {lean New.FrobeniusCycle.defectConditions}
- Cone and slab: `C_h` is the real vectors of defect at most `h` along `(a, a + 1)` and at most `0` along the other simple roots `(b, b + 1)`, at every letter, so `C₀` is cut out by Pieri's inequalities; the slab `Σ(D)` is the vectors with nonnegative entries whose degree `Σ_b β(b, s)` in each letter `s` lies in `[D(s) − 1, D(s)]`. {lean New.FrobeniusCycle.defectCone} {lean New.degreeSlab}
- A point of `C_{−1}` (`exists_mem_defectCone_sum_le`): some integral `σ ≥ 0` lies in `C_{−1}` and has degree at most `P^(2(a + 1)) − 1` in each letter. {lean New.FrobeniusCycle.exists_mem_defectCone_sum_le}
- Counting points (`finrank_defectConditions_mul_pow_le`): for `t ≥ 2(k + 1)`, `σ` as above, `D(s) = n + k + 1` plus the degree of `4tσ` in `s`, and `m = q^j`, `m^(kN) dim S` is at most the index of `L ∩ I⁻` in `L` times the number of points of `m⁻¹ ℤ^(kN)` in `C₀ ∩ Σ(D)`. {lean New.FrobeniusCycle.finrank_defectConditions_mul_pow_le}
- Convex and bounded: `C_h ∩ Σ(D)` is convex, and the part of any set inside a slab is bounded. {lean New.FrobeniusCycle.convex_defectCone_inter_degreeSlab} {lean New.isBounded_inter_degreeSlab}
- Two facts from Mathlib: the boundary of a convex set has volume `0`; and for a bounded measurable `Y` in a real coordinate space whose boundary has volume `0`, the number of points of `Y` with coordinates in `m⁻¹ ℤ`, divided by `m` to the dimension, tends to the volume of `Y` as `m → ∞`.

## Proof
1. Take `σ`, a point of `C_{−1}`, integral, `≥ 0`, of degree at most `P^(2(a + 1)) − 1` in each letter. {lean lines 759-759}
2. Let `D(s) = n + k + 1 + 4t deg_s σ`, where `deg_s σ = Σ_b σ(b, s)` is the degree of `σ` in the letter `s`. {lean lines 760-760}
3. `D(s) ≥ 1`, and as `0 ≤ 4t deg_s σ ≤ 4t (P^(2a′) − 1)` (with `a′ = a + 1`) and `k + 1 ≤ 4t`, `D(s) ≤ n + 4t P^(2a′)`. {lean lines 761-768}
4. `Y = C₀ ∩ Σ(D)` is measurable, bounded and convex, so its boundary has volume `0`, and the index times the number of points of `m⁻¹ ℤ^(kN)` in `Y`, divided by `m^(kN)`, tends to the index times the volume of `Y`. {lean lines 769-779}
5. For each `m = q^j`, counting points bounds `dim S` by that quotient, so `dim S` is at most its limit. {lean lines 780-784}

## About this proof
This turns a count of lattice points into a volume. Counting points bounds `dim S`, scaled by `m^(kN)`, by the number of flags of the Levi subgroup (the index of `L ∩ I⁻` in `L`) times the number of points of the fine lattice `m⁻¹ ℤ^(kN)` in the Pieri cone `C₀`, cut by a slab whose degrees `D(s)` are shifted from `n` by a fixed integral point `σ` of the smaller cone `C_{−1}`. As `m = q^j` grows, those counts divided by `m^(kN)` tend to the volume, because the set is bounded and convex. The proof makes the choice of `D` explicit and checks that it stays in `[1, n + 4t P^(2a′)]`. Its user is 3.6.395 (`index_mul_finrank_defectConditions_le`), which cancels the flags of the Levi subgroup against the share of the cone in the slab.

## Not opened
- The proofs of the point of `C_{−1}`, of counting points, of convexity and boundedness, and the two Mathlib facts.
- The definitions of the Frobenius cycle, the linear substitution and the defect conditions, beyond the words above.
