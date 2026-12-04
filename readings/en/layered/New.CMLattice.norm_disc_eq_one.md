## What this proof uses
- Standing assumptions: `d` is a prime `≡ 7 mod 8`, `p` is a prime, `ι : ℂ → ℂ_p` is a ring homomorphism, `|·|` is the norm of `ℂ_p`, and `C` is a CM lattice for `d`. {lean New.CMLattice.norm_disc_eq_one} {lean New.PrimeSevenModEight}
- CM lattices: a CM lattice for `d` is a lattice `Λ` with a point of order two modulo `Λ` at which `℘''` is `2`, and a square root `a₁` of `12 ℘` there; `Λ` is stable under the integers of `ℚ(√−d)`, and neither `ω` nor `ω̄` times the point lies in `Λ`, `ω = (1 + √−d)/2`. {lean New.CMLattice}
- Scaled discriminant: `s(u) = 288 ℘(u)² / ℘''(u) − 64`; for `u` of order two it is the discriminant of the lattice rescaled so that `℘''(u) = 2`. At the point of order two of a CM lattice it is `a₁⁴ − 64`. {lean PeriodPair.scaledDisc} {lean New.CMLattice.scaledDisc_t}
- One lattice in each class: there are CM lattices `D_𝒞` for `d`, one for each ideal class `𝒞` of `ℚ(√−d)`, the lattice of `D_𝒞` being `c 𝔞` for a nonzero complex number `c` and a nonzero fractional ideal `𝔞` in `𝒞`, and `C = D_𝒞₀` for some class `𝒞₀`. {lean New.CMLattice.exists_forall_isInClass} {lean New.CMLattice.IsInClass}
- Integrality: for any CM lattices `D_𝒞` for `d`, one for each class `𝒞` with lattice in `𝒞` as above, `|ι(s_𝒞)| ≤ 1` for every class `𝒞`, where `s_𝒞` is `s` of `D_𝒞` at its point of order two (and also at `ω` and `ω̄` times that point). {lean New.CMLattice.norm_scaledDisc_le_one}
- Product over the classes: for any such lattices `D_𝒞`, `∏_𝒞 s_𝒞 = (−1)^h`, with `h` the class number. {lean New.CMLattice.prod_scaledDisc_t}

## Proof
1. Put `C` in a family `D_𝒞` of CM lattices for `d`, one in each ideal class, with `C = D_𝒞₀`. {lean lines 794-796}
2. By integrality, `|ι(s_𝒞)| ≤ 1` for each class `𝒞`. {lean lines 797-797}
3. By the product over the classes, and as `ι` and the norm are multiplicative, `∏_𝒞 |ι(s_𝒞)| = |ι((−1)^h)| = 1`. {lean lines 798-799}
4. Norms at most `1` whose product is `1` are all `1`, so `|ι(s_𝒞₀)| = 1`. {lean lines 800-801}
5. As `D_𝒞₀ = C`, `s_𝒞₀` is `a₁⁴ − 64` for `C`, and `ι(a₁⁴ − 64) = ι(a₁)⁴ − 64`, which gives the claim. {lean lines 802-802}

## About this proof
This is the unit property of the discriminant of a CM lattice at its point of order two: `a₁⁴ − 64` has norm `1` at every prime `p`, under any ring map to `ℂ_p`. The proof places `C` among CM lattices, one in each ideal class. Each scaled discriminant is integral, and their product is `±1`, so each one is a unit. Its users are `norm_a₁_le_one`, `chowla_selberg` and `norm_squarePair_two_pow_mul`.

## Not opened
- The proofs of the four lemmas above.
- The definitions of the Weierstrass function `℘`, ideal classes and `ℂ_p`, beyond the words above.
