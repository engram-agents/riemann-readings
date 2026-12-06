## What this proof uses
- Standing assumptions: a number field `K` in the algebraic closure `Ω` of `ℚ`, `G = Gal(Ω/K)`, a profinite group, an integer `ν ≥ 1`, a level `q ≥ 1`, a finite index set `ι`, an open normal subgroup `U` of `G`, and a discrete `G`-module `V` over a commutative ring that is also a `ℤ/ν`-module and is fixed by `U`. {lean New.IsLargeLevel.SplitPlaces.exists_powerResidueSymbols} {lean New.Ω} {lean New.DiscreteModule.TrivialOn}
- Split places `s` for `U` at levels `ν` and `q`: `U` fixes the `ν`-th roots of unity and `ν` divides `q`; distinct primes `v_i`, `i ∈ ι`, prime to `q`, each with a place above it whose Frobenius `φ_i` lies in `U`; inertia above every prime prime to `q` lies in `U`; the primes dividing `q` generate the class groups of the number fields between `K` and `Ω^U`, the field of `U`. {lean New.IsLargeLevel.SplitPlaces}
- The set `I`, for split places: the union of the inertia groups above the primes prime to `q` other than the `v_i`. {lean New.IsLargeLevel.SplitPlaces}
- Units, written multiplicatively: `ζ` is a fixed primitive `ν`-th root of unity, `ζ^j` its power for `j ∈ ℤ/ν`, and `φ_i(w)/w` the quotient for `w ∈ Ωˣ`. {lean New.DiscreteUnits} {lean New.rootPowHom} {lean New.unitsRep}
- Tame generators: `γ_i` lies in the inertia group of the place above `v_i`, and `γ_i w / w = ζ` for some `ν`-th root `w` of a uniformiser of `K` at `v_i`. {lean New.IsTameGeneratorFor}
- The `q`-units `Y` of `Ω^U`: the `y ∈ Ωˣ` fixed by `U` that are units at every place not above a prime dividing `q`; `G/U` acts on them, `g y` for a coset `g`. {lean New.IsLargeLevel.fixedSUnits} {lean New.IsLargeLevel.fixedSUnitsRep}
- Trivialised cocycles: pairs of a map `F` from the places of `Ω` above `q` and infinity to `V` and a continuous `z : G → V` vanishing on `I`, with `g F(p) = F(g p) + z(g)`. {lean New.DiscreteModule.trivialisedCocycles} {lean New.PlaceAboveLevel}
- Power residue symbols for the `γ_i` (`PowerResidueSymbols`): an additive `λ : Y → (ℤ/ν)^ι` with the four properties (i)–(iv) of the statement, read for all `y`, `w`, `i`, pairs `(F, z)`, families `c` and `ξ ∈ V`. {lean New.IsLargeLevel.SplitPlaces.PowerResidueSymbols}
- Kummer characters (`exists_kummer_chars`): if `Γ = Gal(Ω/L)` fixes the `ν`-th roots of unity, there is an additive `ψ` from the `Γ`-fixed units of `Ω` to characters `Γ → ℤ/ν` with `ζ^{ψ(α)(g)} = g(w)/w` whenever `w^ν = α`. {lean New.exists_kummer_chars} {lean New.cyclotomicCharMod}
- The converse half: for that `ψ`, with `L` totally complex and `T` a finite set of finite places of `L` containing those above `ν` such that `Lˣ` and the ideles that are units off `T` generate the finite ideles, an idele whose Artin symbol is killed by `ψ(u)` for every `T`-unit `u` is principal times one that is a `ν`-th power at `T` and a unit off `T`. {lean New.exists_kummer_chars}
- Finitely many places: only finitely many finite places of a number field contain a given positive integer. {lean New.finite_natCast_mem}
- Part (ii) (`snd_eq_zero_of_snd_generators_eq_zero`): with `γ_i` tame generators and `U` acting trivially on `V`, a trivialised cocycle `(F, z)` with every `z(γ_i) = 0` vanishes on `U`. {lean New.IsLargeLevel.SplitPlaces.snd_eq_zero_of_snd_generators_eq_zero}
- Part (iii) (`sum_symbol_smul_snd_generators_eq_zero`): under the same hypotheses, if `ψ` has the Kummer property for `U` and an additive `λ : Y → (ℤ/ν)^ι` has property (i), every trivialised cocycle `(F, z)` satisfies relation (iii) for `λ`. {lean New.IsLargeLevel.SplitPlaces.sum_symbol_smul_snd_generators_eq_zero}
- Part (iv) (`exists_mem_trivialisedCocycles_of_sum_symbol_mul_eq_zero`): if moreover, with the same hypotheses on `ψ` and `λ`, `Ω^U` is totally complex and the converse half holds for `ψ` with `T` the places of `Ω^U` above `q`, then `λ` has property (iv). {lean New.IsLargeLevel.SplitPlaces.exists_mem_trivialisedCocycles_of_sum_symbol_mul_eq_zero}

## Proof
1. Work over the field `Ω^U` of `U`, which contains the `ν`-th roots of unity, with the Kummer characters of its units: relation (iii) will be Artin's law for them, and (iv) its converse. {lean lines 875-880}
2. Split places make `U` fix the `ν`-th roots of unity, so Kummer theory over `Ω^U` gives an additive `ψ` from the `U`-fixed units of `Ω` to characters `U → ℤ/ν`, with the Kummer property and its converse half. {lean lines 881-886}
3. For a `q`-unit `y`, let `λ(y)_i = ψ(y)(φ_i)`, the value of its Kummer character at the Frobenius `φ_i ∈ U`; `λ` is additive because `ψ` is. {lean lines 887-893}
4. The Kummer property at `g = φ_i` is property (i): `ζ^{λ(y)_i} = φ_i(w)/w` whenever `w^ν = y`. {lean lines 894-896}
5. Part (ii) gives property (ii), and part (iii), applied to `ψ` and property (i), gives property (iii). {lean lines 897-898}
6. For (iv), with `Ω^U` totally complex, part (iv) applies to `ψ` and (i), given the converse half for `T` the places above `q`: they are finitely many, contain those above `ν` as `ν ∣ q`, and with `(Ω^U)ˣ` generate the finite ideles by split places. {lean lines 899-901}

## About this proof
The symbols are Kummer characters read at Frobenius elements: `λ(y)_i` records how the Frobenius `φ_i` moves a `ν`-th root of the `q`-unit `y`, which is property (i). Property (ii) concerns the cocycles and the `γ_i` only; relation (iii) is Artin's reciprocity law for the character of `y`; and (iv) is the converse half of Kummer theory, which needs `Ω^U` totally complex and the class-group condition of split places. In the Greenberg–Wiles bounds the statement stands in for Poitou–Tate duality. Its user is `power_residue_reciprocity`, which writes the four properties out as one conjunction.

## Not opened
- The proofs of Kummer theory and of parts (ii), (iii) and (iv).
- The definitions of ideles, the Artin symbol, places, inertia groups and Frobenius elements, beyond the words above.
