## What this proof uses
- Standing assumptions: fields `E`, `E′`, with `E′/E` a step for a character `μ` of the finite ideles of `E`, a CM type on `E` and `E′` a CM number field; a finite set `n`; a prime `p` and `σ ≠ 1` in `Gal(E′/E)` with `σ^p = 1`; `P` over `E′`, fixed by `σ`, the characteristic polynomial of an `n × n` unitary over `E′`; `z` a norm root for `P`. {lean New.exists_global_root}
- Steps: `E′/E` is a step with `μ` if `E` has a primitive root of unity of order `5040`, `E′` is a CM field Galois over `E` of prime degree with an integer of trace `1` down to `E`, and `μ` has open kernel, is trivial on `E^×`, and is trivial on `ι ῑ` for a finite idele `ι` exactly when `ι` is a principal idele times the norm of a finite idele of `E′`. {lean New.IsStep}
- Norm roots: `z` over the finite adeles of `E′` is a norm root for `P` (here with `p` factors and the ideles whose norm `μ` kills) if, once some finite adelic unitary has characteristic polynomial `P`, `det z(A)` is such an idele for each square `A` of any size with `P(A) = 0`, and each such unitary `γ` times `Nm(γ)ᴴ` is `Nm(γ)`, for `Nm = z σ(z) ⋯ σ^{p−1}(z)`. {lean New.IsNormRoot} {lean New.twistedNorm} {lean New.kerCompNorm}
- Root quotients: a matrix `a` is a root quotient of a polynomial `x` at a unitary `γ` if `a x(γ)ᴴ = x(γ)`. {lean New.IsRootQuotient}
- Finite adelic points: conjugation on the finite adeles extends that of `E′`, and mapping the entries of the identity matrix gives the identity, so a unitary over `E′` is a finite adelic unitary whose characteristic polynomial is its own, read over the finite adeles. {lean New.star_algebraMap_finAdele} {lean New.one_map_ringHom} {lean New.Gf}
- Invertible values: `f(Y)` is invertible exactly when `f` is coprime to the characteristic polynomial of `Y`. {lean New.isUnit_aeval_iff_isCoprime}
- Norm roots and inverses: if `z` is a norm root for `P`, some unitary has characteristic polynomial `P`, and `v′ P + v X = 1`, then `P` divides `(X Nm̄(v) − Nm)^{|n|}`, where `Nm̄` conjugates the coefficients of `Nm`. {lean New.IsNormRoot.dvd_pow_of_charpoly_eq}
- Roots on the circle: the complex roots, under any embedding, of a factor of the characteristic polynomial of a unitary matrix over a CM field have absolute value `1`. {lean New.U.mul_star_eq_one_of_mem_roots_of_dvd}
- Permuting factors: `σ`, fixing the nonzero `P`, maps each prime factor of `P` to a prime factor of `P`. {lean New.smul_mem_primeFactors_of_smul_eq}
- CM presentations: if `q` over the CM field `E′` is monic and irreducible and its complex roots, under every embedding, times their conjugates give one rational number, then `L_q = E′[X]/(q)` is a CM field, its root times its conjugate is that number, and evaluation `θ_q` at the root presents the finite adeles of `L_q` as the adelic polynomials modulo `q`. {lean New.adjoinRoot_cm_presentation} {lean New.IsFinAdelePresentation}
- Presentations: `θ_q` is onto, its kernel is the multiples of `q`, it agrees with `E′[X] → L_q`, and if `v` over `E′` represents the conjugate of the root, then conjugating the coefficients of `g` and substituting `v` conjugates `θ_q(g)`. {lean New.IsFinAdelePresentation}
- Norms of values: over a commutative ring `R`, if `det z(Y)` lies in a subgroup `D` of `Rˣ` for every square `Y` over `R` with `P(Y) = 0`, then for each `α` in a finite free `R`-algebra with `P(α) = 0`, the norm of `z(α)` to `R` lies in `D`. {lean exists_mem_coe_eq_norm_aeval_of_forall_det_aeval_mem}
- The Hasse principle at a factor: with `T c = z σ(c)`, for the step, `σ`, `p` and a prime factor `q` with `L_q` CM, `θ_q` onto, killing multiples of `q`, `θ_q(ḡ(v)) = θ_q(g)̄`, `θ_q z` a unit whose norm `μ` kills, and `q` dividing a power of `X Nm̄(v) − Nm`: for `l = p`, or `l = 1` if `σ` fixes `q`, some `y ∈ L_qˣ` and `c`, `θ_q c` a unit, make `θ_q(c)̄ y θ_q(T^l c)` self-adjoint. {lean New.IsStep.exists_isSelfAdjoint_principalIdele_of_dvd_pow} {lean New.principalIdele}
- Transport and gluing: with `v′ P + v X = 1`, presentations `θ_q` as above, `σ` permuting the factors as `τ`, each `θ_q z` a unit, and for each `q` some unit `y` of `L_q` and `c` as in the Hasse principle for `l` the length of the `τ`-orbit of `q`, some `w` over `E′` and `c` make `x = w T c` as in the conclusion. {lean New.exists_isUnit_aeval_and_isRootQuotient_of_isSelfAdjoint}

## Proof
1. Take a unitary `δ` over `E′` with characteristic polynomial `P`, and let `T c = z σ(c)` on polynomials over the finite adeles of `E′`. {lean lines 933-940}
2. Read in the finite adeles, `δ` is a finite adelic unitary `γ₀` with characteristic polynomial `P`, read over the finite adeles. {lean lines 941-944}
3. As `δ = X(δ)` is invertible, `P` and `X` are coprime: `v′ P + v X = 1`. `P` is monic, so nonzero, and its prime factors `q` are monic, irreducible and divide `P`. {lean lines 945-955}
4. As `σ` fixes `P`, it permutes the prime factors of `P`; call the permutation `τ`. {lean lines 956-958}
5. By norm roots and inverses at `γ₀`, applied to `v′ P + v X = 1` read over the finite adeles, `P` divides `(X Nm̄(v) − Nm)^{|n|}` there. {lean lines 959-964}
6. Each `q` divides the characteristic polynomial of the unitary `δ`, so its complex roots have absolute value `1`. {lean lines 965-968}
7. So each `L_q` is a CM field presented by `θ_q`. As `v` inverts the root, and the root's inverse is its conjugate, `θ_q(ḡ(v)) = θ_q(g)̄`. {lean lines 969-989}
8. As `P` vanishes at the root of `q`, the norm-root condition on determinants at `γ₀` and norms of values put the norm of `θ_q z` in the ideles `μ` kills, so `θ_q z` is a unit. {lean lines 990-999}
9. As `τ^p = 1` and `p` is prime, the `τ`-orbit of `q` has length `p`, or `1` with `σ` fixing `q`. The Hasse principle at `q` then gives `y` and `c`. {lean lines 1000-1010}
10. Transport and gluing give `w` and `c`. {lean lines 1011-1013}

## About this proof
This is the global root lemma: from a norm root `z` it builds `x = w z σ(c)`, with `x(γ)` a unit at each finite adelic unitary `γ` killed by the radical of `P`, whose root quotients are root quotients of `c`. The proof splits `P` into its prime factors `q` and works in the CM fields `L_q = E′[X]/(q)`, where evaluation at the root turns adelic polynomials into adeles of `L_q`. At each factor the Hasse principle for the step gives a solution at `q` along the `σ`-orbit of `q`, and the Chinese remainder theorem glues them into one `w` and `c`. Its user is `exists_isUnit_aeval_and_isRootQuotient_le`, which applies it to the characteristic polynomial of one unitary matrix.

## Not opened
- The proofs of the Hasse principle at a factor and of transport and gluing (the orbit argument and the Chinese remainder theorem).
- The proofs of norm roots and inverses, CM presentations and norms of values.
- The definitions of steps, CM types, the finite adeles and their unitary group, beyond the words above.
