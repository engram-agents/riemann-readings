## What this proof uses
- Standing assumptions: filling data `S` of shape `𝔰` over the CM field `E`, with `ϱ` hyperbolic planes; `I`, the index set of the shape, and `k = #I`; `u` in the finite adelic unitary group of `I`; and a subspace `V` of `E^I`. {lean New.Filling.tsum_index_saturatedLattice_le} {lean New.Filling} {lean New.Shape} {lean New.Shape.k}
- Saturated lattices (4.5.252, 4.5.254): `Λ_V` is the `Ô`-span of a chosen basis of adelic points of `V` in `u Ô^I` that is primitive there (after `u⁻¹` it is integral with an integral left inverse), and it is a lattice of rank `dim V`. Here `Ô` is the ring of finite adeles of `E` that are integral at every finite place. {lean New.Filling.saturatedLattice} {lean New.Filling.isLatticeOfRank_saturatedLattice} {lean New.Ô}
- Indices: `[Λ_V : L′]` is the index of a sublattice `L′` in `Λ_V`, and `0` if it is infinite. {lean New.submoduleIndex}
- The ideal zeta sum: `ζ(s)` is the sum of `[Ô : J]^(−s)` over the ideals `J` of finite index in `Ô`, a number in `[0, ∞]`. {lean New.idealZeta}
- The degree of `E` (4.4.1): the filling data include the size condition `(ϱ + 1) [E : ℚ] ≤ 2^(2ϱ)`. {lean New.Filling}
- Powers of the zeta sum: for natural numbers `c`, `v`, `ℓ` with `ℓ [E : ℚ] ≤ 2^v`, we have `ζ(c + v + 4)^ℓ ≤ 1 + 2^(−c)`. A number in `[0, ∞]` whose positive power is at most `1 + 2^(−c)` is at most `2`. {lean New.idealZeta_intAdeles_pow_le} {lean New.le_two_of_pow_le_ofReal}
- Sublattice sums (4.5.260): for a lattice `L` and a natural number `μ`, the sum of `[L : L′]^(−(rank L + μ))` over the sublattices `L′` of finite index in `L` is at most `ζ(μ)^(rank L)`. {lean New.Filling.IsLatticeOfRank.tsum_submoduleIndex_inv_pow_le}

## Proof
1. The size condition, with `ℓ = ϱ + 1`, `v = 2ϱ` and `c = 0`, gives `ζ(2ϱ + 4)^(ϱ+1) ≤ 1 + 2^0 = 2`. {lean lines 575-577}
2. So `ζ(2ϱ + 4) ≤ 2`. {lean lines 578-578}
3. `dim V ≤ k`, since `V` is a subspace of `E^I`. {lean lines 579-579}
4. The sublattice sum bound for `Λ_V`, of rank `dim V`, with `μ = 2ϱ + 4` bounds the sum by `ζ(2ϱ + 4)^(dim V) ≤ 2^(dim V) ≤ 2^k`. {lean lines 580-583}

## About this proof
This is the bound (4.5.422) on the sum of `[Λ_V : L′]^(−dim V − 2ϱ − 4)` over the sublattices `L′` of finite index in `Λ_V`. The sublattice sum bound turns it into a power of the ideal zeta sum of `E`, and the exponent `dim V + 2ϱ + 4` leaves the margin `μ = 2ϱ + 4` for it. The filling data enter only through the size condition on the degree of `E`, which makes `ζ(2ϱ + 4)` at most `2`. Its user is 4.5.423, which sums the discriminant weights over the bounded lattices.

## Not opened
- The proofs of 4.5.254, 4.5.260 and of the two lemmas on powers of the zeta sum.
- The definitions of the filling data, the chosen basis of the saturated lattice and the ideal zeta sum, beyond the words above.
