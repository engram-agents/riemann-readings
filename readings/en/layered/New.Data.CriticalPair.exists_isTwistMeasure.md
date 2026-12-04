## What this proof uses
- Standing assumptions: admissible data with the chosen places; a critical pair `p = (ν, z)`: a character `ν` of `U(1)(𝔸)` of weight `−c`, with `1 ≤ z ≤ 5r` and `z ≤ c ≤ 4b` at each infinite place, `r` the rank and `b` the scale of the data, and tame part trivial off the chosen places; `p` is ramified: its tame part is nontrivial exactly there. {lean New.Data.CriticalPair.exists_isTwistMeasure} {lean New.Data.CriticalPair} {lean New.Data.CriticalPair.IsRamified}
- Tame characters: a tame character `ϑ` is a character of `U(1)(𝔸)` of weight `0` with a modulus `Q`, a finite set of finite places, disjoint from its conjugate and of norm prime to the level and to `M`, the product of the two level primes, and a tame part supported on `Q`; `N(ϑ)` is the product of the norms of the places of `Q`. {lean New.Data.TameChar} {lean New.Data.TameChar.normQ} {lean New.Data.M}
- Twists: a twist is a tame character whose tame part is nontrivial at every place of `Q`. {lean New.Data.Twist}
- Twist measures: `F` is a twist measure of `p` for `I` and `μ` if it has the four properties of the statement, for the exponents `i ∈ I` and the powers `μ` and `μ + 1`. {lean New.Data.CriticalPair.IsTwistMeasure} {lean New.Data.TameChar.IsIntegralMeasure}
- The ratio: `ρ(ϑ) = |L(z, (ν ϑ)⁻¹)| / |L(z, ν⁻¹)|`, both without the Euler factors at the chosen places and their conjugates, the numerator also without those at `Q` and its conjugates. {lean New.Data.CriticalPair.ratio}
- The algebraic part (6.4.35, 6.4.42): for `z ≥ 2` and `2z` indices, `A_p(ϑ)` is the algebraic part of the `L`-value of `p` at `ϑ`, times an integer clearing stabilisers and denominators. {lean New.Data.CriticalPair.HasLiftRank} {lean New.Data.CriticalPair.integralAlgebraicPart}
- The two cases (7.4.327, 7.4.332): for `z ≥ 2` and `2z` indices, `A_p` is a twist measure for `{z}` and `0`; for `z = 1` and `p` ramified, some `F` is a twist measure for `{0, 1}` and `1`. {lean New.Data.CriticalPair.isTwistMeasure_integralAlgebraicPart} {lean New.Data.CriticalPair.exists_isTwistMeasure_of_z_eq_one}

## Proof
1. As `1 ≤ z`, either `z ≥ 2` or `z = 1`. {lean lines 373-374}
2. If `z ≥ 2`, `2z` indices meet the condition of the algebraic part, and `F = A_p` is a twist measure for `{z}` and `0` (7.4.327). {lean lines 375-377}
3. If `z = 1`, take `F` from 7.4.332; no index set meets the condition `z ≥ 2`, so the equation with `A_p` is vacuous. {lean lines 378-379}

## About this proof
The proof only joins two cases. For `z ≥ 2`, the integral algebraic part of the twisted `L`-value at `z`, the squared norm of a theta lift from `U(1)`, interpolates the ratio itself. At `z = 1`, a rank-two period times its conjugate gives the squared ratio instead: there `μ = 1`, and `I` also holds `0`. Its user is 7.4.350, on Stickelberger systems.

## Not opened
- The proofs of 7.4.327 and 7.4.332.
- The definitions of the algebraic part, the base change and the L-functions, beyond the words above.
