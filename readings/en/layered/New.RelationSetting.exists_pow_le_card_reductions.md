## What this proof uses
- Standing assumptions: a prime `ℓ`; a number field `K` in `Ω = ℚ̄`; `m > 0` with `ℓ ∣ m`; a relation setting over `K` with, among its data and conditions, a finite `Gal(Ω/K)`-module `M` killed by `m`, an open normal subgroup `U` fixing `M`, a finite set `S` of primes and, at each prime `v`, a module of allowed functions on its decomposition group. {lean New.RelationSetting.exists_pow_le_card_reductions} {lean New.RelationSetting}
- Cocycles: for a set `P` of primes, `Z(P)` is the group of cocycles `Gal(Ω/K) → M` allowed at each prime of `S`, zero at complex conjugations and unramified outside `S ∪ P`. {lean New.RelationSetting.cocycles}
- Relations: a relation off `T` is a continuous homomorphism from `U` to `M* = Hom(M, ℚ/ℤ)`, equivariant up to the cyclotomic character modulo `m`, extended by zero, unramified outside `T` and satisfying a reciprocity law at split primes outside `T`; its reductions are its images in `M*/ℓ M*`. {lean New.RelationSetting.IsRelation} {lean New.RelationSetting.relations} {lean New.RelationSetting.reductions}
- The hypotheses: `M` has exactly `ℓ` points killed by `ℓ`; `K` has at least four infinite places; `ϰ` is a continuous character to `ℤ_ℓ^×` with `ϰ ≡ 1` modulo `4`, and for some `c`, `ϰ(g) = 1` puts `g` or `g c` in `U`; the allowed functions at `v` are those vanishing where `ϰ` is `1` if `v` lies above `ℓ`, and only `0` otherwise. {lean New.RelationSetting.exists_pow_le_card_reductions}
- Split primes: as `1` can be avoided (it is prime to `m` and no prime divides it), there are a level `q`, distinct split primes `v_i`, `i ∈ ι`, with Frobenius elements `φ_i` in `U` and tame generators `γ_i`, and a finite `T ⊇ S` of primes, such that the primes of `S` divide `q`, the `φ_i` detect the `m`-th roots of `q`-units, and such that the following holds. {lean New.RelationSetting.exists_splitPlaces_forall_exists_mem_relations} {lean New.RelationSetting.avoids_one}
- Split primes, continued: every family `μ_i` of characters of `M` with `∑ μ_i(z(γ_i)) = 0` for all `z` in `Z({v_i})` is the family of values `y(φ_i)` of a relation `y` off `T`. {lean New.RelationSetting.exists_splitPlaces_forall_exists_mem_relations}
- Few cocycles: under the hypotheses, for such `q` and `v_i`, with `𝔨` the number of primes of `S` not above `ℓ`, the number of cocycles in `Z({v_i})` killed by `ℓ`, times `ℓ^(𝔨+1)`, is at most `ℓ^#ι`. {lean New.RelationSetting.card_torsionBy_cocycles_mul_pow_le}
- Many reductions: with `M[ℓ]` the points of `M` killed by `ℓ`, if `P` is finite and every family of characters killing the values at the `γ_i` of `Z(P)` comes from a relation off `T` at the `φ_i`, then `#M[ℓ]^#ι` is at most the number of reductions of relations off `T` times the number of cocycles in `Z(P)` killed by `ℓ`. {lean New.RelationSetting.pow_le_card_reductions_mul}

## Proof
1. Take the split primes for `1`: the level `q`, the primes `v_i` with Frobenius elements `φ_i` and tame generators `γ_i`, and `T ⊇ S`. {lean lines 454-458}
2. Let `t` be the number of cocycles in `Z({v_i})` killed by `ℓ`. Few cocycles gives `t · ℓ^(𝔨+1) ≤ ℓ^#ι`. {lean lines 459-461}
3. Many reductions, with `P = {v_i}` and `#M[ℓ] = ℓ`, gives `ℓ^#ι ≤ #𝓡 · t`, where `𝓡` is the group of reductions of relations off `T`. {lean lines 462-463}
4. As `ℓ^#ι > 0`, step 3 gives `t > 0`. {lean lines 464-464}
5. So `t · ℓ^(𝔨+1) ≤ t · #𝓡`, and cancelling `t` gives `ℓ^(𝔨+1) ≤ #𝓡` for this `T ⊇ S`. {lean lines 465-465}

## About this proof
A count by squeezing: `t` counts the cocycles killed by `ℓ` that are allowed at `S` and unramified outside `S` and the split primes, and the bounds for few cocycles and many reductions give `#𝓡 · t ≥ ℓ^#ι ≥ t · ℓ^(𝔨+1)`. Only four infinite places are used, so the bound is weaker than the Greenberg–Wiles formula. Its user, 7.3.254, applies it to the Kummer setting to show Kummer reductions are plentiful.

## Not opened
- The proofs of the split primes, few cocycles and many reductions.
- The definitions of relation settings, decomposition and inertia groups, Frobenius elements, tame generators and the reciprocity law, beyond the words above.
