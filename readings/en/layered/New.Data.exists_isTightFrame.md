## What this proof uses
- Standing assumptions: data `D` for parameters `P`, with field `E = K(ζ)` (1.3.63) over `K = ℚ(√−d)` (1.3.16), where `ζ` is a primitive root of unity of order `q₁` (1.3.35, 1.3.65); the weight `b` (1.3.62); and the number `f` of infinite places of `E` (1.3.66). {lean New.Data.exists_isTightFrame} {lean New.Parameters.K} {lean New.Data.E} {lean New.Parameters.ζ} {lean New.Data.q₁} {lean New.Data.b} {lean New.Data.f}
- The principal level (1.3.80): `M = p₀ p₁`, the product of the two level primes of `D`, each between `b^10` and `b^11`, so `M` lies in `[b^20, b^22]` (1.3.160). {lean New.Data.M} {lean New.Data.M_mem_Icc}
- Tight frames: a family `w` of elements of `E`, indexed by a finite set, is a tight frame of a given length with multiplicities `c` if each `w_i` lies in the lattice `E ∩ αÔ`, with `α` the idele of the Weil data, and `Σ_i c_i σ(w_i) conj(τ(w_i))` is that length if `σ = τ` and `0` otherwise, for all infinite places `σ`, `τ` of `E`, read through the CM type. {lean New.IsTightFrame}
- Unit forms (2.4.144): at a prime `p`, with its chosen embedding `ιₚ : ℂ → ℂ_p`, an element `y` of `E` has a unit form if `periodFactor · conj(τ(y))` has absolute value `1` at `ιₚ` for every infinite place `τ` of `E`; `periodFactor` is the complex number of 2.4.8. {lean New.Parameters.HasUnitLinearForm} {lean New.Parameters.periodFactor}
- A short frame (2.4.155): there are a length `h` prime to `q₁` with `1 ≤ h ≤ b` and a tight frame `v` of length `h` with all multiplicities `1` such that, at every prime `p` and every embedding `ιₚ`, some power of `ζ` or some member of `v` has a unit form. {lean New.Data.exists_short_isTightFrame_coprime}
- Frames of every large length (2.4.146): if `v` is a tight frame of a length `h` prime to `q₁` with all multiplicities `1`, then for every `R` and every length at least `q₁ h + R (q₁ + h)`, the powers `ζ^i`, `i < q₁`, together with the members of `v`, are a tight frame of that length with multiplicities all at least `R`. {lean New.Parameters.exists_isTightFrame_of_coprime}
- Comparing sizes (1.3.109, 1.3.110, 1.3.144): for natural numbers `X` and `Y`, an upper bound `X ≤ exp(l)` and a lower bound `exp(l′) ≤ Y` with `l < l′` give `X ≤ Y`. {lean New.Data.HasLogUpper} {lean New.Data.HasLogLower} {lean New.Data.nat_le_of_hasLogBound}

## Proof
1. Take the short frame `v`, of length `h`, from 2.4.155. {lean lines 792-792}
2. Put `R = ⌈6 f b⌉`. Then `q₁ h + R (q₁ + h) ≤ M`: comparing sizes, with `h ≤ b` and the size bounds of `q₁` and `f`, shows that the left side is at most `M`, which is at least `b^20`. {lean lines 793-797}
3. By 2.4.146 the powers `ζ^i`, `i < q₁`, and the members of `v` form a tight frame `w` of length `M` with multiplicities `c_i` all at least `R`, so at least `6 f b`. {lean lines 798-802}
4. At each prime `p` and each embedding `ιₚ`, the element with a unit form given by 2.4.155 is a power of `ζ` or a member of `v`, so it is a member `w_i` of `w`. {lean lines 803-805}

## About this proof
This builds the tight frame that the sharpness bound 2.5.178 uses: its length is the principal level `M` and its multiplicities are large. Two tight frames whose lengths `q₁` and `h` are prime to each other combine into frames of every large length, as in the coin problem: every integer from `q₁ h` on is a sum of multiples of `q₁` and `h`, and taking each frame `R` more times makes every multiplicity at least `R`. The powers of `ζ` are the frame of length `q₁`, and the short frame of 2.4.155 is the frame of length `h`. The member with a unit form at each prime comes from the short frame's statement.

## Not opened
- The proofs of 2.4.155 and 2.4.146, and the comparison of sizes, which Lean finds by instance search from the size bounds of `q₁`, `f` and `M`.
- The definitions of the lattice `E ∩ αÔ`, the Weil data, the CM type, the embeddings `ιₚ` and `periodFactor`, beyond the words above.
