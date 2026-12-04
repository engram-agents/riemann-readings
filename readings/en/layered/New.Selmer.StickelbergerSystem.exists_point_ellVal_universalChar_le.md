## What this proof uses
- Standing assumptions: a prime `ℓ`; a CM field `E` in `Ω`, the algebraic closure of `ℚ`; `v` the valuation on `ℚ̄_ℓ` with `v(ℓ) = 1`, cut off below at `0`, with `v(0) = ∞`, and `ℤ̄_ℓ` its valuation ring; places `S₀`, an element `g₀ ∈ Gal(Ω/E)` and a Stickelberger system `Y` for them. {lean New.Selmer.StickelbergerSystem.exists_point_ellVal_universalChar_le} {lean New.ellVal} {lean New.intQpBar} {lean New.Selmer.ellVal_zero}
- Stickelberger systems: a continuous character `ϑ` with `ϑ(g₀) ≠ 1`, a list of `c` integer exponents, and for each finite set `Q` of places an element `Θ_Q` of the group ring of `Cl_Q` over `ℤ̄_ℓ`. A function on `Gal(Ω/E)` is evaluated at `Θ_Q` by reading it on `Cl_Q` and extending linearly (7.4.199). {lean New.Selmer.StickelbergerSystem} {lean New.Selmer.groupRingEval}
- The number of a system (7.4.207): `β_Y = v(1(Θ_∅)) + 2 c v(ϑ(g₀) − 1)`, with `1` the trivial character. {lean New.Selmer.StickelbergerSystem.β}
- Tied primes (7.4.13): among their conditions, `J` is auxiliary for `S₀` and contains a first prime `P₀`, and each `j ∈ J` carries a Frobenius element and a character `h_j` of `Gal(Ω/E)` to `ℤ/ℓ^N`. {lean New.Selmer.IsTiedPrimes}
- The universal character (7.4.213): `ψ_X(g) = ∏_{j ∈ J} (1 + X_j)^{h_j(g)}`, a polynomial over `ℤ̄_ℓ` in variables `X_j`, with the exponents read in `[0, ℓ^N)`. {lean New.Selmer.universalChar}
- The line (7.4.226, 7.4.227): `(1 + X)^{h_{P₀}}` is `ψ_X` on the line where all variables but `X_{P₀}` vanish. At the point with `P₀`-coordinate `y` and the others `0`, the value of `ψ_X` at an element is that of `(1 + X)^{h_{P₀}}` evaluated at `y`. {lean New.Selmer.lineChar} {lean New.Selmer.eval_single_groupRingEval_universalChar}
- At zero (7.4.230): at `X = 0`, the value of `(1 + X)^{h_{P₀}}` at an element of the group ring is that of the trivial character `1`. {lean New.Selmer.coe_eval_zero_groupRingEval_lineChar}
- The Gauss valuation: for `ρ ≥ 0`, `v_ρ(A) = min_i (v(z_i) + ρ i)` for `A = ∑ z_i X^i` over `ℤ̄_ℓ`. It is at most `v(A(0))`, and `v_ρ(A B) = v_ρ(A) + v_ρ(B)` (Gauss's lemma). {lean New.Selmer.gaussVal} {lean New.Selmer.gaussVal_le_eval_zero} {lean New.Selmer.gaussVal_mul}
- The congruence (7.4.235): for tied primes `J`, `N ≠ 0` and any `ρ`, let `P(X, 0)` and `R₀` be the values of `(1 + X)^{h_{P₀}}` at `Θ_J` and `Θ_{P₀}`. Some `R₁` has `v_ρ(R₁) ≤ 2 c #(J ∖ {P₀}) ρ` and `(1 + X)^{c #(J ∖ {P₀})} P(X, 0) ≡ R₀ R₁` modulo `(1 + X)^{ℓ^N} − 1`. {lean New.Selmer.StickelbergerSystem.exists_congruence_lineChar_element}
- The first prime's value (7.4.236): for tied primes `J`, if `β_Y < M ≤ N` and `v(ϑ(φ) − ϑ(g₀)) ≥ M`, with `φ` the Frobenius element of `P₀`, then `v(1(Θ_{P₀})) ≤ β_Y`. {lean New.Selmer.StickelbergerSystem.ellVal_one_element_singleton_le}
- From a congruence to a point (7.4.225): if `(1 + X)^i F ≡ G` modulo `(1 + X)^{ℓ^N} − 1`, `ρ ≤ 1` and `v_ρ(G) < N ρ`, then some `y` with `v(y) ≥ ρ` has `v(F(y)) ≤ v_ρ(G)`. {lean New.Selmer.exists_ellVal_eval_le_gaussVal}

## Proof
1. As `s₀ ≥ 1` and `s₀ ρ < 1`, `ρ ≤ 1`, so `M ≤ N ρ ≤ N`, and `N ≠ 0` as `M > β_Y + 1 > 0`. Let `R₀` be the value of `(1 + X)^{h_{P₀}}` at `Θ_{P₀}`. {lean lines 492-498}
2. The congruence gives `R₁` with `v_ρ(R₁) ≤ 2 c #(J ∖ {P₀}) ρ` and `(1 + X)^{c #(J ∖ {P₀})} P(X, 0) ≡ R₀ R₁` modulo `(1 + X)^{ℓ^N} − 1`. {lean lines 499-503}
3. By the first prime's value, with `β_Y < M ≤ N` and `v(ϑ(φ) − ϑ(g₀)) ≥ M`, `v_ρ(R₀) ≤ v(R₀(0)) = v(1(Θ_{P₀})) ≤ β_Y`. As `2 c #(J ∖ {P₀}) ≤ 2 c #J ≤ s₀`, `v_ρ(R₁) ≤ s₀ ρ`. {lean lines 504-516}
4. By Gauss's lemma, `v_ρ(R₀ R₁) ≤ β_Y + s₀ ρ ≤ β_Y + 1 < M ≤ N ρ`. So the point lemma gives `y` with `v(y) ≥ ρ` and `v(P(y, 0)) ≤ v_ρ(R₀ R₁)`. {lean lines 517-527}
5. Take the point with `P₀`-coordinate `y` and the others `0`; its coordinates have valuation at least `ρ` (`y` by step 4, the others as `v(0) = ∞`). There `P` takes the value `P(y, 0)`, so `v(P) ≤ β_Y + s₀ ρ`. {lean lines 528-533}

## About this proof
This is the bound on a system's polynomial `P = ψ_X(Θ_J)` that twist polynomials need. The proof works on the line through `P₀`, where `P` is congruent, up to a power of `1 + X`, to `R₀ R₁`. Here `R₀` is small at `0` because `ϑ(φ)` is close to `ϑ(g₀)`, and `R₁`, from the Euler factors at the other primes, has small Gauss valuation. The congruence is fine enough, `v_ρ(R₀ R₁) < N ρ`, to pass the bound to a value of `P` at a point of valuation at least `ρ`. Its user is 7.4.260, which takes this point for the system's twist polynomial.

## Not opened
- The proofs of the congruence (7.4.235), the first prime's value (7.4.236), the point lemma (7.4.225) and Gauss's lemma.
- The definitions of auxiliary primes, of `Cl_Q`, of the Euler factors and of the norm relation, beyond the words above.
