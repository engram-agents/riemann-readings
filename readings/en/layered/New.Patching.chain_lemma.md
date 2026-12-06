## What this proof uses
- Standing assumptions: a finite place `w` of a number field `E`, of norm `q`; `N ≥ 1`; a smooth representation `ρ` of `GL_N(E_w)` with a sesquilinear form `B` that is positive definite and `ρ`-invariant; a vector `v ≠ 0` fixed by `GL_N(O_w)` with `T_j v = λ_j v` for the Hecke operators `T_j`; and a uniformiser `ϖ`. {lean New.Patching.chain_lemma} {lean New.IsUnitary} {lean New.heckeGL}
- The Hecke polynomial: `P = Σ_{j ≤ N} (−1)^j q^{j(j−1)/2} λ_j X^{N−j}`. {lean New.heckePoly}
- Chains of roots (`HasRootChain`, here at `δ⁻¹` and `k + 1`): for `δ ≠ 0`, `k ∈ ℕ` and a polynomial `R`, `P(X/δ) = (X − 1)(X − q)⋯(X − q^k) · S` with `S` dividing `R`; then `c, cq, …, cq^k` are roots of `P` for `c = 1/δ`. {lean New.Patching.HasRootChain}
- The pro-`p` Iwahori subgroup `I`: the matrices in `GL_N(O_w)` that are upper triangular with ones on the diagonal modulo the maximal ideal; `U` is the Hecke operator of the double coset `I diag(ϖ, 1, …, 1) I`. {lean New.proIwahori} {lean New.heckeCoset}
- Partial Hecke sums: `v_j` is the sum of `ρ(g) v` over the lattices `g O^N` of colength `j` that contain the first basis vector; `v_0 = v`, and each `v_j` is fixed by `I`. {lean New.partialHecke} {lean New.partialHecke_zero_right} {lean New.partialHecke_mem_levelSpace}
- The mean over `I`: the mean `Π` of `ρ` over `I` is self-adjoint for `B`, and `B(ρ(g) y, z) = B(y, ρ(g⁻¹) z)`. {lean New.compactMean} {lean New.IsUnitary.compactMean_adjoint} {lean New.IsUnitary.adjoint_eq_inv}
- The counts of hyperplanes: `q^{N−1} Π ρ(diag(ϖ, 1, …, 1))` relates `v_j`, `v_{j+1}` and `T_{j+1} v`; read in the dual representation, the same count relates `Π ρ(diag(ϖ, 1, …, 1))⁻¹` on `v_{i+1}` and on `T_{i+1} v` to `v_i`, that inverse carries `T_N v` to `v_{N−1}`, and `T_N v = 0` only for `v = 0`. {lean New.partialHecke_hyperplane_count} {lean New.Patching.partialHecke_hyperplane_count_dual}
- The Hecke operator at `I` (`heckeCoset_mulSingle_zero_eq`): on vectors fixed by `I`, `U` is `q^{N−1} Π ρ(diag(ϖ, 1, …, 1))`. {lean New.heckeCoset_mulSingle_zero_eq}
- Conjugate polynomials: if `A′` is adjoint to `A` on a set that `A` keeps, then on that set a polynomial `G` with conjugated coefficients, evaluated at `A′`, is adjoint to `G(A)`. {lean New.Patching.adjoint_aeval_map_starRingEnd}
- The linear algebra of the chain lemma: for a positive definite `B`, mutually adjoint `A`, `A′`, `q > 1` and vectors `y_j`, `y_0 ≠ 0`, with the recursions of steps 2 to 4, (a) every root `c` of `P` with `qc` not a root has `|c|² ≥ q^N/q²`; and (b) if `δ ≠ 0`, `q^k/δ` is a root and `P = ∏_{i<k} (δX − q^i) · G`, then `G` with conjugated coefficients, evaluated at `A′`, kills `y_0`. {lean New.Patching.chain_lemma_of_adjoint}

## Proof
1. Let `A = u(ϖ)` and `A′ = u(ϖ⁻¹)`, where `u(g) = q^{N−1} Π ρ(diag(g, 1, …, 1)) Π`; then `v_0 = v`, each `v_j` is fixed by `I`, and `A` and `A′` are adjoint to each other for `B`. {lean lines 458-472}
2. The count of hyperplanes gives `A v_j = q^j (λ_{j+1} v − v_{j+1})`. {lean lines 473-476}
3. The dual count gives `λ_N ≠ 0`, as `T_N v ≠ 0`, and `ρ(diag(ϖ, 1, …, 1))⁻¹ (λ_N v) = v_{N−1}`. {lean lines 477-481}
4. From the dual count, `A′ v_{i+1} = q^{N−2−i} ((λ_{i+1}/q^{N−1}) A′ v − v_i)` for `i < N − 1`, `A′ v = q^{N−1} λ_N⁻¹ v_{N−1}`, and `A v_{N−1} = q^{N−1} λ_N v`. {lean lines 482-491}
5. These are the hypotheses of the linear algebra of the chain lemma for `y_j = v_j`, with `λ_0 v = v` as `T_0` fixes `v`; its part (a) is part (a). {lean lines 492-496}
6. For part (b), write `R = S F`; putting `δX` for `X` in the chain gives `P = ∏_{i ≤ k} (δX − q^i) · S(δX)`. {lean lines 497-499}
7. On vectors fixed by `I`, `U` equals `A`, so it keeps them fixed by `I` and has adjoint `A′` there. {lean lines 500-507}
8. With `G = (δX − q^k) · S(δX)`, `q^k/δ` is a root of `P` and `P = ∏_{i<k} (δX − q^i) · G`, so by part (b) of the linear algebra, `G` with conjugated coefficients, evaluated at `A′`, kills `v`. {lean lines 508-513}
9. As `((X − q^k) R)(δX) = F(δX) · G`, conjugate polynomials move this product, conjugated and evaluated at `A′`, onto `v` in the pairing, as `y` is fixed by `I`; its factor from `G` kills `v` by step 8, so the pairing is `0`. {lean lines 514-518}

## About this proof
Two counts of hyperplanes turn the problem into linear algebra: on vectors fixed by `I`, the operator `U` and its adjoint act on the partial Hecke sums `v_j` by recursions whose coefficients are the Hecke eigenvalues `λ_j`. The linear algebra lemma then gives both results at once: the top root `c` of a chain has `|c|² ≥ q^N/q²`, and the roots of a chain below its top can be cancelled against `v`: the operator `U` sees only the top root. The root bound thus no longer needs Tadić's classification of the unitary dual. Its users are `le_norm_sq_of_isRoot_of_not_isRoot_mul` and `pairing_aeval_heckeCoset_eq_zero`.

## Not opened
- The proof of the linear algebra of the chain lemma.
- The proofs of the two counts of hyperplanes and of the Hecke operator at `I`.
