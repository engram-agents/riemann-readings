## What this proof uses
- Standing assumptions: a natural number `n ≠ 0`; a natural number `d` with `d ≡ 3 mod 4`; a CM number field `E` containing `ℚ(√−d)` and a primitive root of unity of order `5040`; an embedding `σ : E → ℂ`; a finite set `B` of finite places of `E`. {lean New.HasQuadSubfield} {lean New.QuadField} {lean New.HasPrimitiveRoot5040}
- CM type with a base place: an embedding `Φ_v : E → ℂ` for each infinite place `v` of `E`, forming a CM type, and a base place `v₀`; `E` has at least two infinite places. {lean New.CMBase} {lean New.CMType}
- Safe places: a finite place `w` of `E` is safe for a level `𝔑` when the place `u` of `ℚ(√−d)` below `w` splits and is prime to the discriminant, `𝔑` is not in `w`, and `𝔑` is in no place of `E` above the conjugate `ū`. {lean New.Variety.IsSafe} {lean New.GaloisRep.IsSplitPrimeToDisc}
- PEL data as this lemma supplies them at a level `𝔑`: PEL data over `E`, for the CM type, of rank `n` and level `𝔑`, whose `β` is the image of `(1 + √−d)/2`, with good reduction at every place safe for `𝔑`. {lean New.Variety.IsSafeGoodPEL} {lean New.PEL} {lean New.PEL.IsGoodAt} {lean New.QuadField.betaK}
- The base place: for an embedding `σ` of `E`, some CM type with a base place has `Φ_{v₀} = σ` and, at every infinite place `v ≠ v₀`, an embedding `Φ_v` whose restriction to `ℚ(√−d)` differs from that of `σ`. {lean New.Variety.exists_cmBase_restrict_ne}
- Data at every level: for a CM type with a base place whose `Φ_v`, at every `v ≠ v₀`, restricts to `ℚ(√−d)` differently from `Φ_{v₀}`, and a finite set `B` of places, some positive integer `N` lies in no place of `B`, and every nonzero level `𝔑` divisible by `N` carries PEL data as above. {lean New.Variety.exists_forall_dvd_exists_isSafeGoodPEL}

## Proof
1. By the base place, take a CM type `Ψ` with base place `v₀` and `Φ_{v₀} = σ`, whose other embeddings restrict to `ℚ(√−d)` differently from `σ`. This is the first half of the claim. {lean lines 468-468}
2. Apply data at every level to `Ψ` and `B`: it gives `N` and, at every nonzero level `𝔑` divisible by `N`, the PEL data. {lean lines 469-469}

## About this proof
The lemma fixes a CM type together with an integer `N`. At the base place the type uses `σ` itself. At every other infinite place it uses an embedding that restricts to `ℚ(√−d)` differently from `σ`; the source shows that such a restriction is the complex conjugate of that of `σ`, since `ℚ(√−d)` has one infinite place. Then `N` avoids the finitely many places in `B`, and every nonzero level divisible by `N` carries PEL data of rank `n` with `β = (1 + √−d)/2`, with good reduction at the places safe for that level. The proof only puts the two lemmas together. Its user is the private lemma `exists_padicRep_of_cuspidal_type_at_embedding`.

## Not opened
- The proofs of the base place and of data at every level, and of `conjugate_comp_eq_of_comp_ne` (PELDataExistence 328-339), which shows the two restrictions are complex conjugate.
- The parts of PEL data beyond rank, level and `β` (the form `ξ`, the torsion group and its Lagrangian, the padded norm), and the definition of good reduction.
