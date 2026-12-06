## What this proof uses
- Standing assumptions: a number field `K` in the algebraic closure `Ω` of `ℚ`, `G = Gal(Ω/K)`, a profinite group, an integer `ν ≥ 1`, a level `q ≥ 1`, a finite index set `ι`, an open normal subgroup `U` of `G`, and a discrete `G`-module `V` over a commutative ring that is also a `ℤ/ν`-module and is fixed by `U`. {lean New.IsLargeLevel.SplitPlaces.power_residue_reciprocity} {lean New.Ω} {lean New.DiscreteModule.TrivialOn}
- Split places `s` for `U` at levels `ν` and `q`: `U` fixes the `ν`-th roots of unity and `ν` divides `q`; distinct primes `v_i`, `i ∈ ι`, prime to `q`, each with a place above it whose Frobenius `φ_i` lies in `U`; inertia above every prime prime to `q` lies in `U`; the primes dividing `q` generate the class groups of the number fields between `K` and `Ω^U`, the field of `U`. {lean New.IsLargeLevel.SplitPlaces}
- The set `I`, for split places: the union of the inertia groups above the primes prime to `q` other than the `v_i`. {lean New.IsLargeLevel.SplitPlaces}
- Units, written multiplicatively: `ζ` is a fixed primitive `ν`-th root of unity, `ζ^j` its power for `j ∈ ℤ/ν`, and `φ_i(w)/w` the quotient for `w ∈ Ωˣ`. {lean New.DiscreteUnits} {lean New.rootPowHom} {lean New.unitsRep}
- Tame generators: `γ_i` lies in the inertia group of the place above `v_i`, and `γ_i w / w = ζ` for some `ν`-th root `w` of a uniformiser of `K` at `v_i`. {lean New.IsTameGeneratorFor}
- The `q`-units `Y` of `Ω^U`: the `y ∈ Ωˣ` fixed by `U` that are units at every place not above a prime dividing `q`; `G/U` acts on them, `g y` for a coset `g`. {lean New.IsLargeLevel.fixedSUnits} {lean New.IsLargeLevel.fixedSUnitsRep}
- Trivialised cocycles: pairs of a map `F` from the places of `Ω` above `q` and infinity to `V` and a continuous `z : G → V` vanishing on `I`, with `g F(p) = F(g p) + z(g)`. {lean New.DiscreteModule.trivialisedCocycles} {lean New.PlaceAboveLevel}
- Power residue symbols for the `γ_i` (`PowerResidueSymbols`): an additive `λ : Y → (ℤ/ν)^ι` with the four properties (i)–(iv) of the statement, read for all `y`, `w`, `i`, pairs `(F, z)`, families `c` and `ξ ∈ V`. {lean New.IsLargeLevel.SplitPlaces.PowerResidueSymbols}
- Power residue reciprocity at split primes (`exists_powerResidueSymbols`): under the standing assumptions, with `γ_i` tame generators and `U` acting trivially on `V`, power residue symbols `λ` exist. {lean New.IsLargeLevel.SplitPlaces.exists_powerResidueSymbols}

## Proof
1. Power residue reciprocity at split primes gives power residue symbols `λ` for the `γ_i`. {lean lines 932-932}
2. Their four properties, in order, are clauses (i), (ii) together with (iii) for each pair, and (iv) of the statement. {lean lines 933-935}

## About this proof
The lemma restates power residue reciprocity at split primes as one conjunction, with the four properties of the symbols written out. Clauses (iii) and (iv) stand in for the Poitou–Tate duality behind the Greenberg–Wiles formula: (iii) is a relation among the values `z(γ_i)` for each `q`-unit, and (iv) says that when `Ω^U` is totally complex every family `c` of coefficients in `ℤ/ν` satisfying the scalar relations `Σ_{i,g} λ(g y)_i c(i,g) = 0` gives, for each `ξ ∈ V`, a cocycle with `z(γ_i) = Σ_g g(c(i,g) ξ)`. Power residue reciprocity itself is proved by Kummer theory and Artin's law. The users are `card_trivialised_of_isHigmanProjective` and `selmerZ1.exists_three_values`.

## Not opened
- The proof of power residue reciprocity at split primes.
- The definitions of places, inertia groups, Frobenius elements, uniformisers and of `G/U` acting on `Y`, beyond the words above.
