## What this proof uses
- Standing assumptions: parameters `P`, with modulus `q₀` and prime `d`, and `ε > 0`. `R_q` is the remainder built from this `d`; `R = R_{q₀}`, and `R₁` is the remainder for `q = 1`. {lean New.eventually_abs_primeRemainder_exp_le} {lean New.Parameters}
- The remainder: for `q ≥ 1` and a prime `d`, `R_q(y) = Σ_{1 ≤ n ≤ y} λ(n) (1/n − 1/y) − log y / φ(q) − c_q`, with `λ(n) = Λ(n) (1 − (n/d))` for `n ≡ 1` modulo `q` and `0` otherwise (`Λ` von Mangoldt, `φ` Euler's function, `(n/d)` the Legendre symbol), and `c_q` the constant for which `R_q(y) → 0` when `d ≠ 2` and `d` does not divide `q`. {lean New.primeRemainder} {lean New.lambdaKResidueClass}
- Parameters: `q₀` is a multiple of `18480` and `d` is a prime with `d ≡ q₀/2 − 1` modulo `q₀`. {lean New.Parameters}
- `d` is large (1.3.13): `d > 64`. {lean New.Parameters.sixty_four_lt_d}
- `d` is prime to the cyclotomic order (1.3.19): `q₁(s) = q₀ · towerDeg(s)` is prime to `d` for every natural number `s`. {lean New.Parameters.coprime_q₁_d}
- The prime number theorem (1.1.36): if `d` is an odd prime and `q` is prime to `d`, then for every natural number `B`, `|R_q(y)| ≤ (log y)^(−B)` for all large `y`. {lean New.eventually_abs_primeRemainder_le}

## Proof
1. Choose a natural number `B ≥ 24/ε`. {lean lines 99-99}
2. `d ≠ 2` because `d > 64`, and `q₀` is prime to `d` because it divides `q₁(0)`, which is. {lean lines 100-101}
3. By the prime number theorem for `q₀` and for `1` (prime to `d`, as to every number), there is `Y` with `|R(y)| ≤ (log y)^(−B)` and `|R₁(y)| ≤ (log y)^(−B)` for all `y ≥ Y`. {lean lines 102-105}
4. For all large integers `x`, `Y ≤ x^(ε/12)` and `x ≥ 1`; fix such an `x` and `l ≥ x^(ε/12)`. {lean lines 106-108}
5. Then `(log e^l)^(−B) = l^(−B) ≤ x^(−εB/12) ≤ x^(−2)`, since `εB/12 ≥ 2`. {lean lines 109-116}
6. As `e^l ≥ l + 1 > l ≥ Y`, step 3 applies at `y = e^l` and, with step 5, gives both bounds. {lean lines 117-117}

## About this proof
The prime number theorem gives the remainders `R` and `R₁` a decay of `(log y)^(−B)` for any fixed `B`. At `y = e^l` this is `l^(−B)`, and for `l ≥ x^(ε/12)` a power of `x`; choosing `B ≥ 24/ε` makes it `x^(−2)`. Its user, `eventually_primeRemainder_natCast_le`, applies it at `l = log x₁`, `x₁` the second cut-off of the data, which places `l` above `x^(ε/12)`.

## Not opened
- The proof of the prime number theorem and of the two facts about `d`.
- The definition of the constant `c_q`, beyond the words above.
