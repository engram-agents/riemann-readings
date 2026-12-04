## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; filling data `S` with shape `𝔰`, `ϱ` hyperbolic planes, `n = ϱ + 1`, `k` the rank of the definite summand, level `M = S.M` and split prime `N = S.N`; a finite set `T` of finite places of `E` closed under conjugation. {lean New.Filling.exists_isFillingData} {lean New.Shape.n} {lean New.Shape.k}
- Size conditions (fields of `S`): `1000 (2ϱ + 2) ≤ k` and `(ϱ + 1) [E : ℚ] ≤ 2^(2ϱ)`. {lean New.Filling}
- Filling data (`IsFillingData`): for a finite-place structure `P` on the product `LocProd T` of the completions at `T`, a place datum `F` on `S.latticeMiddle = latticeMiddleGram 𝔰 N` with `3ϱ + 6` further pairs and an orthonormal part of size `k − (6ϱ + 13)` is a filling datum for `P` if it is large, `P.ψ = S.charOnPlaces T` and its modulus is the component of `M` at `T`. {lean New.Filling.IsFillingData} {lean New.Filling.latticeMiddle} {lean New.Floors.IntegralPlace}
- Large lattice data (`IsLargeLatticeData`): a lattice datum with `m + 1` further pairs is large if `ζ_O(m)^n ≤ 1 + 2^(−n)` for the integers `O` of the place, `m < 9n` and the orthonormal part has at least `53n` vectors; if `P.ψ(y + ȳ) = 1` for every `y` in the ring of the place; and if the unitary group is unimodular, some left Haar measure `ν` being right invariant. {lean New.Floors.IntegralPlace.IsLargeLatticeData} {lean New.Floors.IntegralPlace.IsLatticeData}
- Ideal zeta sums: `ζ_R(s) = Σ_I [R : I]^(−s)`, over the ideals `I` of finite index of `R`. For the integers of `LocProd T` it is at most the sum for the integral finite adeles `Ô` of `E`, and `(ϱ + 1) [E : ℚ] ≤ 2^(2ϱ)` gives `ζ_Ô(3ϱ + 5)^n ≤ 1 + 2^(−n)`. {lean New.idealZeta} {lean New.idealZeta_locProd_le} {lean New.idealZeta_intAdeles_pow_le}
- The place (4.6.133, 4.6.137): `LocProd T` carries a finite-place structure whose character is `S.charOnPlaces T`, the character `y ↦ ψ_f(−y/ϖ)` of the finite adeles read at `T`, with `ϖ` a generator of the different of `E`. That character is trivial on traces. {lean New.Filling.exists_integralPlace} {lean New.Filling.charOnPlaces_add_star} {lean New.Filling.charOnPlaces}
- Lattice data (4.7.452): at a finite place, if `N` and a unit `g` are integral and fixed by the involution, and `k = |ι| + 2j + 1`, then `latticeMiddleGram 𝔰 N` has a lattice datum with `j` further pairs, orthonormal index set `ι` and modulus `g`. {lean New.Floors.IntegralPlace.exists_isLatticeData}
- The level (4.4.129): `S.ideleM` is `M` as a finite idele. {lean New.Filling.ideleM_val} {lean New.Filling.ideleM}
- Unimodularity (4.6.134): on the unitary group `G` of `S.latticeMiddle` over `LocProd T`, the inverse of a left Haar measure is left invariant. {lean New.Filling.isMulLeftInvariant_haar_inv}

## Proof
1. By 4.6.133, `LocProd T` has a finite-place structure `P` with `P.ψ = S.charOnPlaces T`. {lean lines 537-537}
2. As `1000 (2ϱ + 2) ≤ k`, exactly `k = (k − (6ϱ + 13)) + 2(3ϱ + 6) + 1`. As `N` and the component of `M` at `T` come from natural numbers, they are integral and fixed by the involution, and 4.7.452 gives a lattice datum `F` with `3ϱ + 6` further pairs and that modulus. {lean lines 538-547}
3. As `F` has `3ϱ + 6 = m + 1` further pairs, here `m = 3ϱ + 5`. The zeta sum of the integers of `LocProd T` at `m` is at most that of `Ô`, so its `n`-th power is at most `1 + 2^(−n)`. {lean lines 548-550}
4. Also `m < 9n` and `53n ≤ k − (6ϱ + 13)`, `P.ψ` is trivial on traces (4.6.137), and the inverse `ν` of a left Haar measure on `G` is right invariant and, by 4.6.134, left invariant. So `F` is large, and a filling datum for `P`. {lean lines 551-556}

## About this proof
A filling datum is the local datum at `T`: the product of the completions there, as a finite place, carrying a lattice datum of the right shape whose character and modulus are the ones the data `S` fix. The proof builds it from the place of 4.6.133 and the lattice datum of 4.7.452, and then checks that the datum is large. The two size conditions on `S` give two of the conditions for that: the first leaves room in the orthonormal part, and the second gives the zeta bound. The bound `m < 9n` holds outright, triviality on traces is 4.6.137, and unimodularity is 4.6.134. Its users, 4.4.666, 4.6.220 and 4.7.663, take a filling datum from here.

## Not opened
- The proofs of 4.6.133, 4.6.134, 4.6.137, 4.7.452 and the two zeta bounds.
- The definitions of the place structure, place data, lattice data and the middle Gram matrix, beyond the words above.
