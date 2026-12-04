## What this proof uses
- Standing assumptions: a CM field `E` with a CM type and Weil data; a finite index set `n`; a set `A` of finite places; `G_f` the finite adelic unitary group (`g` in `GL_n(𝔸_f)` with `gᴴ g = 1`), and `localLevel n A` its points whose component at each place of `A` is integral with integral inverse. {lean New.SiegelWeil.tsum_ofReal_norm_vacuumCoeff_le} {lean New.Gf} {lean New.localLevel}
- The multiplier: the finite multiplier `Δ_f(g)` of `g ∈ G_f` is never `0`, and `|Δ_f(g)|²` is the index of `Ô^n ∩ g⁻¹ Ô^n` in the standard lattice `Ô^n`, `Ô` the integral finite adeles. {lean New.finMultiplier} {lean New.finMultiplier_ne_zero} {lean New.norm_finMultiplier_sq} {lean New.stdLattice}
- Vacuum coefficients: for `M ∈ ℕ` and an automorphic character `b` (a continuous character of the norm-one adeles with values in the unit circle, trivial on `E`), `vacuumCoeff M b g = (b(det g) Δ_f(g)^M)⁻¹`, `det g` the determinant of `(1, g)` as a norm-one adele. {lean New.AutChar} {lean New.SiegelWeil.vacuumCoeff}
- Coset representatives: each coset `γ` of `localLevel n A` has a chosen representative `g_γ`, equal to `1` at every place outside `A` and its conjugates, and the coefficient at `g_1` has modulus `1`. {lean New.SiegelWeil.cosetRep} {lean New.SiegelWeil.norm_vacuumCoeff_cosetRep_one}
- Steps: a step at `w` is a line in the `n`-space over the residue field at `w` with a neighbour class, the residue of a uniformizer times a finite adele supported at `w` with a pole of order at most `1` and integral trace; `stepWeight(w)` is the number of steps at `w` times `q_w^(−M/2)`, where `q_w > 1` is the order of the residue field. {lean New.SiegelWeil.NeighbourStep} {lean New.SiegelWeil.stepWeight} {lean New.FinPlace.q} {lean New.FinPlace.one_lt_q}
- The walk: there are points `ρ_σ ∈ G_f`, one for each step `σ` at a place `w` of `A` or its conjugate, such that every coset `γ ≠ 1` has a step `σ` with `q_w |Δ_f(g_{ρ_σ γ})|² ≤ |Δ_f(g_γ)|²`. {lean New.SiegelWeil.exists_steps_q_mul_norm_finMultiplier_le} {lean Set.conjClosure}
- Comparison: if `ε > 0` and `ε |Δ_f(g′)|² ≤ |Δ_f(g)|²`, then `|vacuumCoeff M b g| ≤ ε^(−M/2) |vacuumCoeff M b g′|`. {lean New.SiegelWeil.norm_vacuumCoeff_le_of_mul_sq_le}
- Summation along a walk: let points carry heights in `ℕ`, steps `σ` act injectively, and `c_σ`, `φ` and `B` take values in `[0, ∞]`. If each point other than a base point has a step `σ` that lowers its height, with `φ` at the point at most `c_σ` times `φ` at its image under `σ`, then the sum of `φ` is at most `B` if `φ(base) + (∑_σ c_σ) B ≤ B`. {lean New.tsum_le_of_walk}

## Proof
1. Take the points `ρ_σ` of the walk. The height of a coset `γ` is the index of `Ô^n ∩ g_γ⁻¹ Ô^n` in `Ô^n`, which equals `|Δ_f(g_γ)|²`. {lean lines 628-633}
2. Let `φ(γ) = |vacuumCoeff M b g_γ|`, and `c_σ = q_w^(−M/2)` for a step `σ` at `w`. Summing `c_σ` over the steps at each place gives `stepWeight(w)`, so `∑_σ c_σ` is the sum of the weights in the hypothesis. {lean lines 634-642}
3. For `γ ≠ 1`, the walk gives a step `σ` at `w` with `q_w |Δ_f(g_{ρ_σ γ})|² ≤ |Δ_f(g_γ)|²`. As `q_w > 1` and `Δ_f ≠ 0`, the height drops, and the comparison with `ε = q_w` gives `φ(γ) ≤ c_σ φ(ρ_σ γ)`. {lean lines 643-653}
4. At the trivial coset `φ = 1`, and as `∑_σ c_σ ≤ 1/3`, `1 + (1/3)(3/2) ≤ 3/2`. {lean lines 654-659}
5. Each `ρ_σ` acts injectively on the cosets, so summation along the walk with `B = 3/2` gives the bound. {lean lines 660-660}

## About this proof
The sum is bounded by a descent. Each nontrivial coset steps to one closer to the standard lattice, its height being the lattice index `|Δ_f|²`, and a step at `w` costs at most the factor `q_w^(−M/2)`. With total weight at most `1/3` the sum is at most the geometric series `1/(1 − 1/3) = 3/2`; as the sum is taken in `[0, ∞]`, no summability is needed in advance. Its users are `summable_norm_vacuumCoeff` and `tsum_compl_one_norm_vacuumCoeff_le`.

## Not opened
- The proofs of the walk through neighbours, of the comparison, of summation along a walk and of the formula for `|Δ_f|²`.
- The definitions of the multiplier `Δ_f`, of neighbour classes and of automorphic characters, beyond the words above.
