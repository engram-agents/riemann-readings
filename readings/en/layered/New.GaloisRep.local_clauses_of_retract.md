## What this proof uses
- Setting: `ℓ` is a prime with an isomorphism `ιℓ : ℂ ≅ ℚ̄_ℓ` fixed, `Ω` the algebraic closure of `ℚ`, and a place of `Ω` a valuation subring of `Ω`; `c⁻¹(A)` is the place of the `z` with `c(z)` in `A`. A local datum at `A` is an embedding of `Ω` in `ℚ̄_ℓ` inducing `A`, with its map of the decomposition group of `A` to `Gal(ℚ̄_ℓ/ℚ_ℓ)`. {lean New.GaloisRep.local_clauses_of_retract} {lean New.ClosurePlace} {lean New.GalRep} {lean New.GaloisRep.PadicPlaceEmbedding}
- Finite type (`IsFiniteTypeAt`): if `ℓ` is a unit at `A`, `ρ` is trivial on the inertia elements near `1`; and `ρ` is potentially crystalline along every local datum at `A`. {lean New.GaloisRep.IsFiniteTypeAt}
- Jumps related by `R` (`JumpsRelAt`): for every local datum at `A` with embedding `ε`, every `γ` agreeing with some `g ∈ Gal(ℚ̄_ℓ/ℚ_ℓ)` and every integer `u`, `R` holds between the multiplicity of `u` in `J` at `ιℓ⁻¹ ∘ g⁻¹ ∘ ε` on `E` and that of `u` as a Hodge–Tate jump of `ρ` at `γ`. {lean New.GaloisRep.JumpsRelAt}
- Killing (`PolyKillsAt`): a polynomial `Q` over `ℚ̄_ℓ` kills `s` at `A` if `Q(ρ(s)) = 0` when `ℓ` is a unit at `A`, and, along every local datum at `A`, for every Weil pair of `s`, `ρ` is potentially crystalline there and `Q` kills its linear Frobenius. {lean New.GaloisRep.PolyKillsAt}
- Retract, finite type (`isFiniteTypeAt_of_retract`): with `c`, `φ` open, `S`, `P`, `P′` as in the statement and `P′P = 1`, if `ρ′` is of finite type at `A′`, so is `ρ` at `A`. {lean New.GaloisRep.isFiniteTypeAt_of_retract}
- Retract, jumps (`jumpsRelAt_of_retract`): with the same data, `φ` not required open, `PP′ = 1` as well and `c(i(z)) = z` on `E`, jumps of `ρ′` at `A′` related by `R` to `σ ↦ J(σ ∘ i)` give jumps of `ρ` at `A` related by `R` to `J`. {lean New.GaloisRep.jumpsRelAt_of_retract}
- Retract, killing (`polyKillsAt_of_retract`): with the same data, `φ` not required open, and `s ∈ S`, a polynomial `Q` that kills `s` for `ρ′` at `A′` kills `φ(s)` for `ρ` at `A`. {lean New.GaloisRep.polyKillsAt_of_retract}

## Proof
1. The three clauses are the three retract lemmas: (a) the one for finite type; (b) the one for jumps, given `PP′ = 1`; (c) the one for killing, for each `s ∈ S` and each `Q`. {lean lines 525-527}

## About this proof
Near `1`, the hypothesis cuts `ρ ∘ φ` out of `ρ′`: as `P′P = 1`, `ρ(φ(g)) = P′ ρ′(g) P` for `g` in `S`. So each local condition passes from `ρ′` at `A′` to `ρ` at `A`, with `c` moving the place and the local data. Away from `ℓ` this is direct: if `φ(g)`, for `g` in `S` near `1`, is in the inertia group of `A`, then `g` is in that of `A′`, so `ρ′(g) = 1` gives `ρ(φ(g)) = P′P = 1`, and `φ` being open carries "near `1`" over; and `Q(ρ(φ(s))) = P′ Q(ρ′(s)) P`. Clause (b) also asks `PP′ = 1`, so that `P` is invertible and the jumps of `ρ′` at `A′` equal those of `ρ` at `A`. The lemma goes from `ρ′` to `ρ` only; it is the form in which these conditions are carried through subrepresentations, restriction and conjugation, for instance in `New.Selmer.isFiniteTypeAt_and_hasJumpsAt_of_conjPlace`.

## Not opened
- The proofs of the three retract lemmas.
- The definitions of the decomposition and inertia groups of a place, potential crystallinity, Hodge–Tate jumps, Weil pairs, their linear Frobenius and killing above `ℓ` (`IsKilledBy`), beyond the words above.
