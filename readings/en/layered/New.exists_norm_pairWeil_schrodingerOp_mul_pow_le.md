## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; hermitian spaces `S`, `T` over `E` with index sets `I`, `I′` and signs; automorphic characters `χ₁`, `χ₂`; finite index sets `p`, `q`. {lean New.exists_norm_pairWeil_schrodingerOp_mul_pow_le} {lean New.WeilData} {lean New.AutChar}
- The data: a set `P` of finite places disjoint from its conjugate; `Ψ` a Schwartz–Bruhat function above `P` on finite adelic maps from `S` to `T`; `φ₀` in the finite part of the data space `𝒮` of Hom(S, T), the span of the finite Heisenberg translates of the vacuum; natural numbers `𝔑`, `A`; reals `Y`, `Z`. {lean New.IsSchwartzBruhat} {lean Set.IsConjDisjoint} {lean New.Space.finitePart}
- The pair representation: `ω(g, h)` is `χ₁(det h) χ₂(det g)⁻¹` times the Weil operator of `u ↦ h u g⁻¹`, for `g`, `h` in the adelic unitary groups of `S` and `T`. {lean New.pairWeil}
- The vectors: for a Fock vector `v` of Hom(S, T), `v ⊗ Ψ ⊗ φ₀` is `∫ v(η) ϱ(η)(Ψ⊗ φ₀) dη`, with `ϱ(η)` the Heisenberg operator and `Ψ⊗` the operator of `Ψ` on `𝒮`; `(v, φ) ↦ v ⊗ φ` is bounded bilinear. {lean New.Space.integrated} {lean New.Space.schrodingerOp}
- Moments: `‖v‖_𝔑` is `∫ (1 + ‖η‖)^𝔑 |v(η)| dη`, with `‖η‖` the sup norm and `dη` Lebesgue measure over a power of `π`, and `‖v‖_0` is the norm of `v`. {lean New.Fock.fockMoment} {lean New.Fock.fockMoment_zero}
- Short pairs: rational `D` (`I′ × p`) and `c` (`I × q`) are one for `g`, `h`, `ℓ`, `Ψ` and a bound `τ` if their columns are lattice vectors at `h` and `g` of lengths at most some `μ`, `μ′`, `μ μ′ ≤ τ`, one span is isotropic, `ℓ` is invariant under `ϱ` of the maps `w cᴴ J_S` (`w` rational, `J_S` the form), and a support or mean condition holds. {lean New.IsShortPair}
- The short-pair bound, here of order `𝔑 + A`: for `P`, `Ψ`, `φ₀` as above there is `C₁ ≥ 0` such that, whenever `D`, `c` form a short pair for `g`, `h`, `ℓ`, `Ψ` and `τ`, each `v` with `‖v‖_(𝔑 + A)` finite has `‖ℓ(ω(g, h)(v ⊗ Ψ ⊗ φ₀))‖ ≤ C₁ ‖ℓ ∘ ω(g, h)‖ |τ|^(𝔑 + A) ‖v‖_(𝔑 + A)`. {lean New.exists_norm_schrodingerOp_le_of_isShortPair}

## Proof
1. The short-pair bound gives `C₁`. Let `R v = v ⊗ Ψ ⊗ φ₀`, a bounded linear map, `C′ = C₁ |Z|^(𝔑 + A) + ‖R‖` and `C = C′ |Y| 2^(𝔑 + A)`. {lean lines 322-329}
2. Fix `v`, `g`, `h`, `ℓ`, `ρ ≥ 1` and `H > 0` as in the statement, and let `L = ℓ ∘ ω(g, h)` and `Q = ‖v‖_(𝔑 + A)`. The growth hypothesis gives `‖L‖ ≤ |Y| (ρ H)^A`. {lean lines 330-335}
3. If `H > 2`, take the short pair for the bound `Z ρ (2/H)`. The short-pair bound gives `‖L(R v)‖ ≤ C₁ |Z|^(𝔑 + A) ‖L‖ (ρ (2/H))^(𝔑 + A) Q`, which is at most `C′ ‖L‖ (ρ (2/H))^(𝔑 + A) Q`. {lean lines 336-346}
4. If `H ≤ 2`, then `ρ (2/H) ≥ 1`, and `‖v‖ = ‖v‖_0 ≤ Q` as the weight `(1 + ‖η‖)^(𝔑 + A)` is at least `1`, so `‖L(R v)‖ ≤ ‖R‖ ‖L‖ ‖v‖ ≤ C′ ‖L‖ (ρ (2/H))^(𝔑 + A) Q`, as `C₁ ≥ 0`. {lean lines 347-358}
5. By steps 3 and 4, multiplied by `H^𝔑`, and step 2, `‖L(R v)‖ H^𝔑 ≤ C′ |Y| (ρ H)^A (ρ (2/H))^(𝔑 + A) Q H^𝔑`, and the powers of `H` cancel to give `C Q ρ^(𝔑 + 2A)`. {lean lines 359-362}

## About this proof
This is a decay estimate: against a functional of growth `(ρ H)^A`, the data `v ⊗ Ψ ⊗ φ₀` pair to `O(H^(−𝔑))`, at the cost of `ρ^(𝔑 + 2A)`. For large `H` a short pair of length `Z ρ (2/H)` gains `(ρ (2/H))^(𝔑 + A)` through the short-pair bound; for `H ≤ 2` that factor is at least `1`, and the bounded map `R` suffices. Its users are the decay of the pair theta kernel on onto and injective data (`pairTheta_decay_of_onto`, `pairTheta_decay_of_injective`), the Siegel–Weil remainder bound 6.3.105 (`exists_norm_theta_sub_zeroTerm_le`) and the splitting sum (`exists_tsum_thetaTerm_schrodingerOp_le`).

## Not opened
- The proof of the short-pair bound.
- The definitions of the Weil operators, the Heisenberg operators, the Fock space, the operator `Ψ⊗`, the lattice at `g` and the mean condition, beyond the words above.
