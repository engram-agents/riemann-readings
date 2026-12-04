## What this proof uses
- Standing assumptions: `d` is a prime `≡ 7 mod 8`, `K = ℚ(√−d)`, `h` is its class number, `U` the number of units of its integers, and `χ` the Legendre symbol modulo `d`. {lean New.CMLattice.sum_kronecker_terms} {lean New.PrimeSevenModEight} {lean New.QuadField}
- CM lattices: a CM lattice `C` is a lattice `Λ` with a point of order two modulo `Λ`, scaled so that `℘''` there is `2`, with a square root `a₁` of `12 ℘` there; `Λ` is stable under the integers of `K`, and neither `ω` nor `ω̄` times the point lies in `Λ`, `ω = (1 + √−d)/2`. Its discriminant `g₂³ − 27 g₃²`, `g₂`, `g₃` its Weierstrass invariants, is `a₁⁴ − 64`. {lean New.CMLattice} {lean New.CMLattice.disc_eq}
- Ideals and lattices: `(v, 𝔞) ↦ v 𝔞` sends a nonzero complex number `v` and a nonzero fractional ideal `𝔞` of `K` to a module over the integers of `K`. {lean New.QuadField.scaledIdeal} {lean New.CMLattice.latticeModule}
- The two L-functions: `ζ₁(s) = (s − 1) ζ(s)`, `ζ` the Riemann zeta function, is entire, with `ζ₁(1) = 1` and derivative `γ` at `1`, `γ` Euler's constant; `L(s, χ)` is entire, as `χ` is not principal. The constant is `c = γ − Re L′/L(1, χ)`. {lean New.entireL} {lean New.quadTwist} {lean New.chowlaSelbergConst} {lean New.analyticAt_entireL}
- Kronecker's limit formula: for a lattice of area `A`, that of a fundamental parallelogram, and discriminant `g₂³ − 27 g₃²`, and `q > 0`, there is a real function `F` with `F(1) = π q`, right derivative `F(1) (2γ − log(A / (q π²)) − log |g₂³ − 27 g₃²| / 6)` at `1`, and `F(s) = (s − 1) Σ_{l ≠ 0} (|l|² / (q A))^(−s)`, over the lattice, for `1 < s < 2`. {lean New.kronecker_limit} {lean PeriodPair.area}
- Summing over the classes: for `C_i` as in the statement, `q = 2/√d` and real `s > 1`, if the sums of `(s − 1) (|l|² / (q area(C_i)))^(−s)` over the nonzero `l` in the lattice of `C_i` exist, they add up over `i` to `ζ₁(s) U L(s, χ)`. {lean New.CMLattice.riemannZeta₁_mul_entireL_eq_sum}

## Proof
1. For each class `i`, take the function `F_i` of Kronecker's limit formula for the lattice of `C_i` and `q = 2/√d`, and put `Z(s) = ζ₁(s) U L(s, χ)`. {lean lines 591-598}
2. For `1 < s < 2`, each `F_i(s)` is the sum over the lattice of `C_i` (Kronecker's third clause), so summing over the classes gives `Z(s) = Σ_i F_i(s)`. {lean lines 599-602}
3. As the discriminant of `C_i` is `a₁⁴ − 64`, `Σ_i F_i` has right derivative `π q S` at `1`, `S` the left side of the statement. `Z` is continuous at `1`, `Σ_i F_i` from the right, and they agree just to the right of `1`, so `Z(1) = Σ_i F_i(1)`. {lean lines 603-614}
4. As `ζ₁(1) = 1` and each `F_i(1) = π q`, `U L(1, χ) = h π q`, which is not `0`. The right derivatives at `1` agree too, so `γ U L(1, χ) + U L′(1, χ) = π q S`. {lean lines 615-621}
5. Dividing by `U L(1, χ)`, `L′/L(1, χ) = S/h − γ`, a real number, so `S = h (2γ − c)`. {lean lines 622-629}

## About this proof
Kronecker's limit formula gives, for one lattice, the first two terms at `s = 1` of its Epstein zeta function. Over one lattice for each ideal class, these zeta functions add up, for real `s > 1`, to `U` times the Dedekind zeta function of `K`, which is `ζ(s) L(s, χ)`, `ζ` the Riemann zeta function. The values at `1` then give the class number formula `U L(1, χ) = h π q`, and the next terms give the sum of the constant terms through `L′/L(1, χ)`. Its user, the formula of Chowla and Selberg, turns this sum, after scaling by a unit, into the area of a single lattice.

## Not opened
- The proofs of Kronecker's limit formula and of the sum over the classes.
- The definitions of `ζ₁` and of the L-function beyond the words above.
