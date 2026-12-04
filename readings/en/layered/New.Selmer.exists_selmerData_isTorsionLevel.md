## What this proof uses
- Standing assumptions: admissible data `D` with CM field `E`, `f` infinite places, primes `p₀, p₁` and target rank `D.r`; a prime `ℓ` with `ℂ ≅ ℚ̄_ℓ`; finitely many `ℓ`-adic representations `R_i`, `i ∈ I`, of `Gal(ℚ̄/E)`, each a main summand, so of rank at most `D.r`. {lean New.Selmer.exists_selmerData_isTorsionLevel} {lean New.Selmer.IsMainSummandLike}
- The place and the constant: `w` is a chosen place above `p₀ p₁`, prime to `ℓ`, and `g₀` the chosen generator of tame inertia at `w`; `c₀ = (4f + 3) D.r v_ℓ(o)`, with `v_ℓ` the `ℓ`-adic valuation and `o` the chosen group order. {lean New.IsPlaceOver.tameGenerator} {lean New.Data.chosenGroupOrder}
- Places (7.2.4, 7.2.5): the bad places `S₀` are those dividing `ℓ p₀ p₁` or the level of `D`. {lean New.Selmer.placesAboveM} {lean New.Selmer.badPlaces} {lean New.placesDividing}
- Selmer data: over a coefficient ring `O`, the integers of a finite Galois extension of `ℚ_ℓ`, a Selmer datum `T` for `S₀` and `g₀` has a lattice representation `T.ρ`, places, local relations and an error `β_T`, a global term plus local lengths, counted in units where `O/ℓ` has length `1`. {lean New.Selmer.SelmerDatum} {lean New.Selmer.SelmerDatum.β} {lean New.CoeffRing} {lean New.CoeffRing.normLength}
- Lattices and relations: `T.ρ` is a lattice in `R` if it is conjugate to `R` over `ℚ̄_ℓ`, and `crysRelations` are the linear relations holding on the crystalline cocycles at some place above `ℓ`. {lean New.Selmer.IsLatticeIn} {lean New.Selmer.crysRelations}
- Torsion level: `μ` is a torsion level for data `T_i` if `β_{T_i} + 1 < μ` and the residue field of `O` has more than `2 rank(T_i) len(O/ℓ^μ) + 1` elements, for every `i`, `len` the length over `O`. {lean New.Selmer.IsTorsionLevel}
- Main summands (7.4.323): over all large `O` a main summand `R` has a Selmer datum `T` for `S₀` and `g₀`, with `T.ρ` a lattice in `R`, places those above `ℓ p₀ p₁`, crystalline relations and `β_T ≤ (4f + 3) rank(R) v_ℓ(o)`. {lean New.Selmer.IsMainSummandLike.eventually_exists_selmerDatum}
- Large residue fields: for every `C` and every coefficient ring there is a larger one, `O`, whose residue field has more than `C len(O/ℓ) + 1` elements. {lean New.Selmer.frequently_lt_card_residueField}

## Proof
1. Each `R_i` is a main summand, so its rank is at most `D.r`. {lean lines 317-318}
2. By 7.4.323, for all large `O` each `R_i` has a Selmer datum `T` that is a lattice in `R_i`, with places above `ℓ p₀ p₁`, crystalline relations and `β_T ≤ (4f + 3) rank(R_i) v(o)`; as `I` is finite, all large `O` serve every `i` at once. {lean lines 319-327}
3. Large residue fields occur among arbitrarily large rings, so some such `O` has a residue field with more than `2 D.r (c₀ + 2) len(O/ℓ) + 1` elements. Take it and its data `T_i`, lattices in the `R_i` with those places and relations. {lean lines 328-330}
4. As the rank of `R_i` is at most `D.r`, `β_{T_i} ≤ c₀`. {lean lines 331-333}
5. So `β_{T_i} + 1 ≤ c₀ + 1 < c₀ + 2`. {lean lines 334-336}
6. As `len(O/ℓ^(c₀ + 2)) = (c₀ + 2) len(O/ℓ)` and the rank is at most `D.r`, `2 rank(T_i) len(O/ℓ^(c₀ + 2)) + 1 ≤ 2 D.r (c₀ + 2) len(O/ℓ) + 1`, which is less than the size of the residue field. So `c₀ + 2` is a torsion level. {lean lines 337-342}

## About this proof
The lemma prepares the input of its user 7.4.363, which applies the general twisting theorem to the Selmer data of main summands: Selmer data for all of them at once, over one coefficient ring, with one torsion level that works for all of them. The bound on each `β_{T_i}` comes from 7.4.323 and does not depend on the ring. So the ring is what the proof must choose, and it must be large twice: large enough to carry the data, and with a residue field large enough for the level `c₀ + 2`. The data `T_i` are then those that 7.4.323 gives over it.

## Not opened
- The proofs of 7.4.323 and of the existence of large residue fields.
- The definitions of main summands, Selmer data, their number `β_T`, the crystalline relations and the chosen group order, beyond the words above.
