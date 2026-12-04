## What this proof uses
- Standing assumptions: a number field `E` and `G = Gal(ℚ̄/E)`; naturals `ℓ ≠ 0`, `q` and `s`; finitely many locally constant homomorphisms `h_j : G → ℤ/q`, `j ∈ σ`; a representation `ρ` of `G` by square matrices over a commutative ring `O`, locally constant modulo `ℓ^s`; a finite set `S` of finite places of `E`; and a set `R` of linear relations on cocycles. {lean New.Selmer.exists_isLeast_length_selmerAtPoint} {lean New.Selmer.reduceModPow}
- The module `Sel(ξ)`: for a ring map `τ : O → O′` and a point `ξ` with coordinates `ξ_j ∈ O′`, the locally constant cocycles with values in column vectors over `O′/ℓ^s` for the twist `g ↦ ψ_ξ(g) τ(ρ(g))` (with `ψ_ξ(g) = ∏_j (1 + ξ_j)^(h_j(g))`, `h_j(g)` read in `[0, q)` if `q ≠ 0`), the cocycles being unramified outside `S` and obeying the relations `R` mapped by `τ`. {lean New.Selmer.selmerAtPoint} {lean New.Selmer.pointTwist} {lean New.Selmer.universalChar}
- A matrix for all points (7.4.142): under the standing assumptions, some matrix `A` of polynomials over `O` in variables `X_j`, `j ∈ σ`, with finitely many columns, has for every commutative ring `O′`, ring map `τ` and point `ξ` a `Sel(ξ)` isomorphic as an `O′`-module to the kernel of `A(ξ)`, coefficients through `τ`, on column vectors over `O′/ℓ^s`. {lean New.Selmer.exists_matrix_selmerAtPoint_equiv} {lean New.Selmer.matrixKernel}
- Maximal minors: for a matrix over a ring and an element `c`, the minors whose size is the number of columns, of the matrix formed by its rows and those of `c` times the identity; a repeated row gives the minor `0`. {lean New.Selmer.maximalMinors}
- Lengths from minors: for a matrix over a ring `Λ` with finitely many columns, a ring map `ev` from `Λ` to a discrete valuation ring `O′`, and `c ∈ Λ` with `ev(c) ≠ 0`, the length of the kernel of the mapped matrix on column vectors over `O′/ev(c)` is the least `v(ev(P))` over its maximal minors `P` with `c`, `v` counting the factors of a uniformiser. {lean New.Selmer.isLeast_length_matrixKernel}

## Proof
1. Take the matrix `A` of 7.4.142, and for `𝓜` its maximal minors with `ℓ^s`, polynomials over `O` in the `X_j`. {lean lines 446-448}
2. Over a discrete valuation ring `O′` of characteristic zero, with a ring map `τ` and a point `ξ`, `Sel(ξ)` is isomorphic as an `O′`-module to the kernel of `A(ξ)`, coefficients through `τ`, on column vectors over `O′/ℓ^s`. {lean lines 449-449}
3. The two have the same length, and `ℓ^s` is the value at `ξ` of the constant polynomial `ℓ^s`, nonzero as `ℓ ≠ 0` and `O′` is a domain of characteristic zero. So by the lemma on minors that length is the least `v(P(ξ))`, `P ∈ 𝓜`. {lean lines 450-451}

## About this proof
The length of `Sel(ξ)` depends on the point, and the theorem makes it polynomial: the least valuation of a value at `ξ` of one of a fixed set of polynomials. The set is read off one matrix that presents every `Sel(ξ)` at once (7.4.142): its maximal minors with `ℓ^s`. Characteristic zero is used only to keep `ℓ^s` nonzero, and `𝓜` may be infinite, as `A` may have infinitely many rows. Its user, 7.4.144, keeps one polynomial of `𝓜`, sharp at a chosen point.

## Not opened
- The proofs of 7.4.142 and of the lemma on minors.
- The definitions of the Selmer module, the twist `ψ_ξ`, cocycles and lengths, beyond the words above.
