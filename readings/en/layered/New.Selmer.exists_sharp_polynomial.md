## What this proof uses
- Standing assumptions: a number field `E` and `G = Gal(ℚ̄/E)`; naturals `ℓ ≠ 0`, `q` and `s`; finitely many locally constant homomorphisms `h_j : G → ℤ/q`, `j ∈ σ`; a representation `ρ` of `G` by square matrices over a commutative ring `O`, locally constant modulo `ℓ^s`; a finite set `S` of finite places of `E`; and a set `R` of linear relations on cocycles. {lean New.Selmer.exists_sharp_polynomial} {lean New.Selmer.reduceModPow}
- The module `Sel(ξ)`: for a ring map `τ : O → O′` and a point `ξ` with coordinates `ξ_j ∈ O′`, the locally constant cocycles with values in column vectors over `O′/ℓ^s` for the twist `g ↦ ψ_ξ(g) τ(ρ(g))`, `ψ_ξ(g) = ∏_j (1 + ξ_j)^(h_j(g))` with `h_j(g)` read in `[0, q)` if `q ≠ 0`, unramified outside `S` and obeying the relations `R` mapped by `τ`. {lean New.Selmer.selmerAtPoint} {lean New.Selmer.pointTwist} {lean New.Selmer.universalChar} {lean New.selmerModule}
- Lengths (7.4.143): for `P` over `O` in variables `X_j`, `j ∈ σ`, `P(ξ)` takes coefficients through `τ`, and `v` counts the factors of a uniformiser of `O′`. There is a set `𝓜` of such polynomials with, at every point `ξ` over a discrete valuation ring `O′` of characteristic zero and any `τ`, the length of `Sel(ξ)` the least of the `v(P(ξ))`, `P ∈ 𝓜`. {lean New.Selmer.exists_isLeast_length_selmerAtPoint}

## Proof
1. Take the set `𝓜` of 7.4.143. {lean lines 467-467}
2. At `ξ₀` the least value is attained: some `P ∈ 𝓜` has `v(P(ξ₀))` equal to the length of `Sel(ξ₀)`. {lean lines 468-468}
3. At any point `ξ` over such a ring the length of `Sel(ξ)` is the least of the `v(P′(ξ))`, `P′ ∈ 𝓜`, so it is at most `v(P(ξ))`. {lean lines 469-469}

## About this proof
7.4.143 bounds the length of `Sel(ξ)` by a whole set of polynomials, and is sharp only for the least of them, which may change with the point. This theorem trades that for one polynomial: it is sharp at the chosen point `ξ₀` and an upper bound at every point over a discrete valuation ring of characteristic zero. As the source's module notes say, the set comes from maximal minors in the proof of 7.4.143. Its user, 7.4.253, takes two such polynomials, sharp for two different Selmer modules at two different points.

## Not opened
- The proof of 7.4.143, and the matrix over the polynomial ring whose maximal minors form `𝓜`.
- The definitions of the Selmer module, its length and the valuation, beyond the words above.
