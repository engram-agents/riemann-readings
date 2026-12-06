## What this proof uses
- Standing assumptions: a large lattice datum `F` at a finite place, with `ν + 1` further hyperbolic pairs, level unit `g`, ring of integers `R`, group `G` and Haar measure; a shape with `ϱ` hyperbolic planes, `n = ϱ + 1` and definite rank `k`; a group `Z` with `K(g) ≤ Z ≤ K`, for `K` the integral unitary group and `K(g)` its congruence subgroup of level `g`. {lean New.Floors.IntegralPlace.IsLargeLatticeData.lintegral_shells_le} {lean New.Floors.IntegralPlace.IsLargeLatticeData} {lean New.Floors.PlaceData.IntermediateGroup} {lean New.Floors.PlaceData.groupMeasure}
- The data of the bound: the gauge `Γ` of scale `α`, an integral self-conjugate unit, with constant `Λ`; heads `p`, `q` of length `j ≤ ϱ` for `Γ`, with `g⁻¹` of size 1 if `j ≠ 0`; `φ : G → [0, ∞]`; `ε ∈ [0, ∞]`; a natural number `ℓ` with `ℓ + 10⁸ n⁴ ≤ k`. {lean New.Floors.IntegralPlace.IsLargeLatticeData.gauge} {lean New.Floors.Size.IsHead}
- Notation: `W` is the Bessel vector of `Z`; `H` the head density of `p`, `q`; `Φ(y)` the form majorant and `P(y)` the weighted square product of `Γ`, `p`, `q`, `W` at `y`; `s` the volume exponent; `Ω` the shell normalization of `W`. {lean New.Floors.PlaceData.IntermediateGroup.besselVector} {lean New.Floors.PlaceData.headDensity} {lean New.Floors.PlaceData.formMajorant} {lean New.Floors.Gauge.weightedSquareProduct} {lean New.Floors.PlaceData.volumeExponent} {lean New.Floors.PlaceData.shellNormalization}
- Ranks (4.7.82, 4.7.90): the orthonormal basis of `F` has `k − 2ν − 3` vectors (its rank count); outside two blocks of rank `2ν + 4`, `k − 6ν − 11` are free; `s` is that number minus `3n + ν + 2`, so `s = k − 7ν − 3n − 13`; largeness gives `ν < 9n`. {lean New.Floors.PlaceData.blockRank} {lean New.Floors.PlaceData.volumeExponent} {lean New.Floors.IntegralPlace.IsLargeLatticeData}
- Dyadic shells (4.7.529, 4.7.534): the shell of an ideal `J` of `R` is the set of positions `y` such that the common denominators in `R` of the entries of `(y − 1)/g` are exactly `J`; `S_i` is the union of the shells of the `J` of finite index whose least power of `2` at least `[R : J]` is `2^i`. {lean New.Floors.PlaceData.idealShell} {lean New.Floors.PlaceData.dyadicShell}
- Denominators (4.7.530): for every `y ∈ G` those common denominators form an ideal `J` of `R` of finite index. {lean New.Floors.IntegralPlace.IsLargeLatticeData.exists_denominator_ideal}
- Positions (4.7.526): a point `y` with `Φ(y) ≠ 0` is a position of `F`. {lean New.Floors.IntegralPlace.IsLargeLatticeData.mem_positions_of_formMajorant_ne_zero}
- Dyadic shells are shells (4.7.536): each `S_i` is a shell of height `2^i` for `Γ`, `p`, `q`, `W`. {lean New.Floors.IntegralPlace.IsLargeLatticeData.isShell_dyadicShell}
- The cut Bessel vector (4.7.505): `W` is a cut Bessel function. {lean New.Floors.IntegralPlace.IsLargeLatticeData.isCut_besselVector}
- Mass of a floor (4.7.180): for any gauge, the mass of floor `j` is at most `Λ^(99·13 n)` times the volume of the vectors of size 11, to the power of the number of free basis vectors. {lean New.Floors.Gauge.floorMassLe_one} {lean New.Floors.PlaceData.FloorMassLe}
- Normalization (data_normalised, 4.7.514): the kernel bound of the place is `1`, and the squared pairing norm of `W` times the unipotent mass is at most `Z.massRatio`. {lean New.Floors.IntegralPlace.data_normalised} {lean New.Floors.IntegralPlace.IsLargeLatticeData.pairingNormSq_mul_le_massRatio} {lean New.Floors.PlaceData.IntermediateGroup.massRatio}
- The constant (4.7.129, 4.7.130): `Λ ≥ 2`, so `Λ ≥ 1`. {lean New.Floors.Gauge} {lean New.Floors.Gauge.one_le_loss}
- The sum over the shells (4.7.316): if shells `S_i` of height `2^i` cover the support of `φ`, `W` is cut, `V ≥ 1` bounds the mass of floor `j`, `φ ≤ Φ`, `φ² ≤ (V ε^s)² P` on positions when `ε < 1`, and `9·10⁷ n⁴ + ℓ ≤ s`, then `H ∫φ ≤ V min(1, ε)^ℓ Λ^(4·10⁸ n⁴) Ω`. {lean New.Floors.Gauge.lintegral_le_of_shells}

## Proof
1. `s = k − 7ν − 3n − 13` with `ν < 9n` and `ℓ + 10⁸ n⁴ ≤ k` gives `9·10⁷ n⁴ + ℓ ≤ s`. {lean lines 282-286}
2. Let `φ(y) ≠ 0`. Then `Φ(y) ≠ 0`, so `y` is a position (4.7.526), and it lies in the shell of its ideal of denominators `J` (4.7.530), so in `S_i` for `2^i` the least power of `2` at least `[R : J]`. {lean lines 287-294}
3. Let `V = 2^(1287 n)`, so `V ≥ 1`. 4.7.180 for the gauge of scale `1`, whose constant is `2`, bounds the mass of floor `j` by `V`, as in this gauge the vectors of size 11 are the integral ones, of volume `1`. {lean lines 295-299}
4. If `ε < 1`, at each position `φ(y)² ≤ (ε^s)² P(y) ≤ (V ε^s)² P(y)`, as `V ≥ 1`. {lean lines 300-303}
5. `Ω` is the unipotent mass times the squared pairing norm of `W`, as the kernel bound is `1` and the floor moduli multiply to the unipotent mass; 4.7.514 bounds that by `Z.massRatio`. {lean lines 304-305}
6. 4.7.316, with the shells of 4.7.536, `W` cut by 4.7.505, step 2 for the cover and steps 1, 3 and 4, gives `H ∫φ ≤ V min(1, ε)^ℓ Λ^(4·10⁸ n⁴) Ω`. {lean lines 306-310}
7. By step 5 and `V ≤ Λ^(1287 n)` (as `Λ ≥ 2`), this is at most `min(1, ε)^ℓ Z.massRatio Λ^(1287 n + 4·10⁸ n⁴)`. As `Λ ≥ 1`, `n ≥ 1` and `1287 n + 4·10⁸ n⁴ ≤ 10⁹ n⁴`, that is at most the bound claimed. {lean lines 311-317}

## About this proof
This is the sum over the shells (4.7.316) at the finite places. The shells are dyadic: a position goes into `S_i` by the index of the ideal of denominators of `(y − 1)/g`, and 4.7.536 shows these are shells of height `2^i`. The mass bound is taken in the gauge of scale `1`, so the factor `V` is a power of `2`, absorbed into a power of `Λ`; the normalization is bounded by the mass ratio of `Z`, by 4.7.514.

## Not opened
- The proofs of 4.7.180, 4.7.316, 4.7.505, 4.7.514, 4.7.526, 4.7.530 and 4.7.536.
- The definitions of the positions, heads, shells, the form majorant, the weighted square product, the head density, the shell normalization, the mass ratio, the Bessel vector, the cut condition, the gauge and the floor-mass bound, beyond the words above.
