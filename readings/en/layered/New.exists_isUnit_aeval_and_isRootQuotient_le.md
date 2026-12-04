## What this proof uses
- Standing assumptions: fields `E`, `E′` with `E′/E` a step for a character `μ` of the finite ideles of `E`, and a CM type on `E′` restricting to that of `E`; a finite set `n`; `σ ≠ 1` in `Gal(E′/E)`; `δ` unitary over `E′` (`δᴴ δ = 1`) with characteristic polynomial `P`, and `σ P = P`. {lean New.exists_isUnit_aeval_and_isRootQuotient_le} {lean New.CMTypeOver}
- Steps: `E′/E` is a step with `μ` if `E` has a primitive root of unity of order `5040`, `E′` is a CM field Galois over `E` of prime degree with an integer of trace `1` down to `E`, and `μ` has open kernel, is trivial on `E^×`, and is trivial on `ι ῑ` for a finite idele `ι` exactly when `ι` is a principal idele times the norm of a finite idele of `E′`. {lean New.IsStep}
- Norm roots: `z` is a norm root of `P` (here with `[E′ : E]` factors and the ideles whose norm `μ` kills) if, once some finite adelic unitary has characteristic polynomial `P`, `det z(A)` is such an idele for every square `A` with `P(A) = 0`, and each such unitary `γ` times the adjoint of the value of `z (σ z) ⋯ (σ^([E′:E]−1) z)` at `γ` is that value. {lean New.IsNormRoot} {lean New.twistedNorm} {lean New.kerCompNorm} {lean New.IsRootQuotient}
- Global roots: for `σ^p = 1`, `p` prime, `z` a norm root with `p` factors of the `σ`-fixed characteristic polynomial `P` of a unitary matrix over `E′`, some `w` over `E′`, finite adelic `c` make, at each finite adelic unitary `γ` killed by `P`'s radical, `x′ = w z (σ c)` invertible at `γ`; each matrix that times `x′(γ)ᴴ` gives `x′(γ)`, times `c(γ)ᴴ` gives `c(γ)`. {lean New.exists_global_root}
- Values: applying a ring map to the entries of a matrix and the coefficients of a polynomial commutes with evaluation; and the radical of the characteristic polynomial of a normal matrix over a CM field kills it. {lean New.map_aeval_matrix} {lean New.aeval_radical_charpoly}

## Proof
1. As `E′/E` is Galois, `Gal(E′/E)` has `[E′ : E]` elements, so `σ^[E′:E] = 1`. {lean lines 492-493}
2. As `[E′ : E]` is prime (a step), global roots, applied to `P`, the characteristic polynomial of `δ`, give `z₀` and `b`; reorder `z₀ z (σ b)` as `z₀ (σ b) z`. {lean lines 494-495}
3. Take these `z₀` and `b`. Given `ν` with characteristic polynomial `P`, it remains that the radical of `P` kills `ν` as a finite adelic point. {lean lines 496-496}
4. Mapping to the finite adeles commutes with evaluation, and over `E′` the radical of `P` kills `ν`, as a unitary matrix is normal. {lean lines 497-498}

## About this proof
This lemma puts the global root lemma in the form used for the twisted trace identity: the same `z₀` and `b` work for every unitary matrix over `E′` with the given characteristic polynomial, read as a finite adelic point. The only work is the hypotheses: `σ` has order dividing the prime `[E′ : E]`, and the radical of `P` kills each such matrix because unitary matrices are normal. Its user is `exists_isRootQuotient_of_isNormRoot`.

## Not opened
- The proof of the global root lemma.
- The definitions of CM types over a subfield, the unitary group and the finite adelic points, beyond the words above.
