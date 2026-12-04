## What this proof uses
- Standing assumptions: data `D` with `m = D.m` lifts, the twisted triangle `z = false`, and `i`, `n` with `i + n + 1 < m`. {lean New.Data.exists_triangleTransposedLift_adjoint_comm}
- Nodes and lifts (5.4.96, 5.4.98): `F_{i,n}` is the space of forms at the node `(i, n)`, and, for an `m`-fold twist `ϑ`, `λ : F_{i,n} → F_{i,n+1}` is the theta lift for `ϑ` that adds one block. {lean New.Data.TriangleForm} {lean New.Data.triangleLift} {lean New.Data.MFoldTwist}
- Transposed and reversed lifts (5.4.127, 5.4.128, 5.4.123, 5.4.124): for a polynomial `Φ` and a finite datum `Ψ` (a function on matrices modulo the modulus of the triangle), `δ_{Φ,Ψ} : F_{i,n+1} → F_{i+1,n}` is the transposed lift along the left pair, and `ρ_{Φ,Ψ} : F_{i+1,n} → F_{i,n+1}` the reversed lift; `nextDatum Ψ` extends `Ψ` to the next column. {lean New.Data.triangleTransposedLift} {lean New.Data.triangleReversedLift} {lean New.Data.EdgePoly} {lean New.Data.EdgeDatum} {lean New.Exchange.nextDatum}
- Pairs (5.4.125, 5.4.126): `Φ` is a left-pair polynomial at `(i, n)` if it makes an edge along the left pair from `(i + 1, n)` to `(i, n + 1)`, and a reversed-pair polynomial if it makes one in the other direction. {lean New.Data.IsLeftPair} {lean New.Data.IsReversedPair}
- The Fourier datum and the translation (5.4.133, 5.4.147, 5.4.97): `Ψ̂ = fourierDatum Ψ` is the Fourier transform of the conjugate of `Ψ`, `Ψ̂₊` that of `nextDatum Ψ`, and `τ_n` on `F_{i,n}` is right translation by the inverse of the scalar matrix `reversalScalar` of column `n`. {lean New.Data.fourierDatum} {lean New.Data.reversalScalar} {lean New.Data.triangleRep}
- Moduli (`HasAbsUpToNormPower`, 5.4.60): a function `c` of the twist has modulus `g` if `|c(ϑ)|² = C N(ϑ)^s g(ϑ)²` for all `ϑ`, with `N(ϑ)` the norm of the modulus of `ϑ` and a real `C` and an integer `s` that do not depend on `ϑ`; moduli multiply (5.4.61). {lean New.Data.HasAbsUpToNormPower} {lean New.Data.HasAbsUpToNormPower.mul}
- Reversed pairs exist (5.4.136): for `i + n < m` there is a reversed-pair polynomial at `(i, n)`. {lean New.Data.exists_isReversedPair}
- The transposed lift by the reversed one (5.4.149, 5.4.150): for a left-pair `Φ` and a reversed-pair `Φ′` at `(i, n)`, some `c` of modulus `1` has `⟪δ_{Φ,Ψ} u, y⟫ = c(ϑ) ⟪u, ρ_{Φ′,Ψ̂}(τ_n y)⟫` (5.4.149), and some other such `c` has `⟪u, ρ_{Φ′,Ψ̂}(τ_n y)⟫ = c(ϑ) ⟪δ_{Φ,Ψ} u, y⟫` (5.4.150), for all `ϑ`, `Ψ`, `u ∈ F_{i,n+1}` and `y ∈ F_{i+1,n}`. {lean New.Data.exists_inner_triangleTransposedLift_eq} {lean New.Data.exists_inner_triangleReversedLift_eq}
- The reversed commutation (5.4.146): for reversed-pair `Φ₀′`, `Φ₁′` at `(i, n)`, `(i, n + 1)`, some `γ` of modulus `1` has `⟪v, λ(ρ_{Φ₀′,Ψ̂} y)⟫ = γ(ϑ) ⟪v, ρ_{Φ₁′,Ψ̂₊}(λ y)⟫` for all `ϑ`, `Ψ`, `y ∈ F_{i+1,n}` and `v ∈ F_{i,n+2}`. {lean New.Data.exists_triangleLift_triangleReversedLift_comm}
- The lift and the translation (5.4.151): for `i + n < m` and each `ϑ`, some `η` with `|η| = 1` has `λ(τ_n y) = η τ_{n+1}(λ y)` for all `y ∈ F_{i,n}`. {lean New.Data.exists_triangleLift_reversalScalar_eq}
- The conclusion: for left-pair `Φ₀`, `Φ₁` at `(i, n)`, `(i, n + 1)`, some `c′` of modulus `1` has, for all `ϑ`, `Ψ`, `v ∈ F_{i,n+2}` and `v′ ∈ F_{i,n+1}` with `⟪λ u, v⟫ = ⟪u, v′⟫` for all `u ∈ F_{i,n+1}`, `⟪δ_{Φ₀,Ψ} v′, y⟫ = c′(ϑ) ⟪δ_{Φ₁,nextDatum Ψ} v, λ y⟫` for all `y ∈ F_{i+1,n}`. {lean New.Data.exists_triangleTransposedLift_adjoint_comm}

## Proof
1. Take reversed-pair polynomials `Φ₀′`, `Φ₁′` at `(i, n)` and `(i, n + 1)`. {lean lines 555-556}
2. 5.4.149 with `Φ₀`, `Φ₀′` gives `c₀`; 5.4.150 with `Φ₁`, `Φ₁′` gives `c₁`; 5.4.146 gives `γ`; and 5.4.151 at `(i + 1, n)` gives `η(ϑ)`, a function of modulus `1`. {lean lines 557-562}
3. Take `c′ = c₀ γ η c₁`, of modulus `1` as moduli multiply. {lean lines 563-564}
4. Fix `ϑ`, `Ψ`, `v`, `v′`, `y`, and let `y′ = τ_n y`. Then `⟪δ_{Φ₀,Ψ} v′, y⟫ = c₀ ⟪v′, ρ_{Φ₀′,Ψ̂} y′⟫ = c₀ ⟪v, λ(ρ_{Φ₀′,Ψ̂} y′)⟫`, as `v′` is the adjoint image of `v`. {lean lines 565-573}
5. By 5.4.146 this is `c₀ γ ⟪v, ρ_{Φ₁′,Ψ̂₊}(λ y′)⟫`, and `λ y′ = η τ_{n+1}(λ y)`; 5.4.150 at `(i, n + 1)`, with `nextDatum Ψ` and `λ y`, then gives `c₀ γ η c₁ ⟪δ_{Φ₁,nextDatum Ψ} v, λ y⟫`. {lean lines 574-578}

## About this proof
This is the second commutation relation of the twisted triangle, the adjoint law of its squares: the transposed lift of the adjoint image `v′` of `v` is, against `y`, a constant of modulus `1` times the transposed lift of `v` in the next column, against `λ y`. The transposed lift is, up to such constants, the adjoint of the reversed lift after a translation; so the relation is the adjoint of the reversed commutation (5.4.146), with the translation moved past `λ` at the cost of a scalar of absolute value `1`. Its user is the construction of the triangle's descents (5.4.154), where it gives the adjoint law of the squares.

## Not opened
- The proofs of 5.4.136, 5.4.146, 5.4.149, 5.4.150 and 5.4.151.
- The definitions of the grid spaces and their forms, the theta lifts, the transposed and reversed lifts, the pairs and their polynomials, the Fourier datum, the scalar matrices and `nextDatum`, beyond the words above.
