## What this proof uses
- Stickelberger bounds: throughout, `c ≥ 1` and `j ≥ 1` are whole numbers, and `X` is a Stickelberger bound for `c` and `j` when clauses (i) and (ii) of the statement hold. {lean New.OddPart.IsStickelbergerBound}
- Bernoulli integers: for each whole number `v`, `η(v) = (j + 2)! cʲ⁺¹ B_{j+1}(v/c)` is an integer, and at a residue `v` mod `c` it is taken at the representative `0 ≤ v < c`; the lemma also gives a congruence for power sums, not used here. {lean New.OddPart.exists_sq_dvd_factorial_mul_sum_pow_sub}
- Trivial zeros: for a complex Dirichlet character `χ` mod `c` and `j ≥ 1`, `L(χ, −j) = 0` exactly when `χ(−1) = (−1)ʲ`. {lean New.OddPart.LFunction_neg_nat_eq_zero_iff}
- Hurwitz's formula: `∑ χ(v) η(v) = −(j + 2)! (j + 1) c L(χ, −j)`, the sum over the residues `v` mod `c`. {lean New.OddPart.sum_mul_bernoulli_eq_neg_mul_LFunction}
- Nonvanishing: for a complex Dirichlet character `χ` mod `c`, if `χ(−1) = −(−1)ʲ`, then `∑ χ(v) η(v) ≠ 0`. {lean New.OddPart.sum_mul_bernoulli_ne_zero}
- Character eigenvectors: if a matrix on the units mod `c` has entry `g(v/s)` at `(s, v)` for an integer-valued `g`, each character `ψ` mod `c`, with values in any commutative ring, is an eigenvector with eigenvalue `∑ ψ(v) g(v)`; if no complex eigenvalue is `0`, the determinant is not `0`. {lean New.OddPart.mulVec_mulChar_eq_sum_smul} {lean New.OddPart.det_ne_zero_of_forall_sum_mul_ne_zero}
- Bernoulli bound: `|B_{j+1}(y)| < 17 (j + 1)!` for `0 ≤ y ≤ 1` and `j ≥ 1`. {lean New.OddPart.abs_bernoulliFun_lt}
- Determinant bound: a square matrix whose entries have absolute value at most some bound has determinant of absolute value at most the factorial of its size times the bound to the power of its size. {lean Matrix.det_le}
- Choice of `b`: for a prime `p`, one of `1 + c` and `1 + 2c` is prime to `p`, and for that `b` the product `(bʲ − 1)(bʲ⁺¹ − 1)` divides the four factors `(1 + c)ʲ − 1`, `(1 + c)ʲ⁺¹ − 1`, `(1 + 2c)ʲ − 1`, `(1 + 2c)ʲ⁺¹ − 1` times any whole number. {lean New.OddPart.exists_modEq_one_coprime_dvd_of_prime}
- Size bound: with `K = (j + 2)! cʲ⁺¹ (j + 1)!`, the four factors times a whole number at most `φ(c)! (64 K)^φ(c)` are at most `2^((c + j + 3)^6)`. {lean New.OddPart.mul_sub_one_mul_le_two_pow_of_le}
- Voronoi's congruence: for a character `ψ` mod `c` with values in a commutative ring without additive torsion, and `b ≡ 1` mod `c` prime to `m ≥ 1`, `(j + 2)! (j + 1) c bʲ ∑ ⌊b u/(c m)⌋ uʲ ψ(u) ≡ (bʲ⁺¹ − 1) ∑ ψ(v) η(v)` mod `m`, the first sum over `0 ≤ u < c m`, the second over the residues `v` mod `c`. {lean New.OddPart.voronoi_congruence_bernoulli}

## Proof
1. Let `η` be the Bernoulli integers and `K = (j + 2)! cʲ⁺¹ (j + 1)!`. {lean lines 395-409}
2. For residues `v` mod `c` let `g(v)` be `2η(v)`, plus `(−1)ʲ` at `v = 1` and `1` at `v = −1`, and let `T` be the integer matrix on the units mod `c` with entry `g(v/s)` at `(s, v)`. {lean lines 410-412}
3. For a complex character `χ` the eigenvalue `∑ χ(v) g(v)` is `2 ∑ χ(v) η(v) + (−1)ʲ + χ(−1)`. If `χ(−1) = −(−1)ʲ` it is twice a nonzero sum; otherwise, as `χ(−1) = ±1`, `χ(−1) = (−1)ʲ`, the sum is a multiple of `L(χ, −j) = 0` and the eigenvalue is `±2`. {lean lines 413-423}
4. Let `X` be the four factors times `|det T|`; it is not `0`, since `det T ≠ 0` by step 3 and `c, j ≥ 1`. {lean lines 424-428}
5. The Bernoulli bound gives `|η(v)| < 17 K` for `0 ≤ v ≤ c`, so the entries of `T` are at most `64 K`. The determinant bound, on the `φ(c)` units, and the size bound give `X ≤ 2^((c + j + 3)^6)`. {lean lines 429-439}
6. Clause (i) is the choice of `b`. {lean lines 440-440}
7. For clause (ii), the eigenvector equation for `ψ`, multiplied by the adjugate of `T`, shows that `∑ ψ(v) g(v)` divides `det T` in `O`. As `det T` divides `X` up to sign, `X = h ∑ ψ(v) g(v)` for some `h` in `O`. {lean lines 441-448}
8. As `ψ(−1) = −(−1)ʲ`, the eigenvalue is `2 ∑ ψ(v) η(v)`, and Voronoi's congruence, which applies since a domain of characteristic 0 has no additive torsion, gives clause (ii) with `w = h (j + 2)! (j + 1) c bʲ`. {lean lines 449-459}

## About this proof
One integer does two jobs. The four factors make clause (i) hold whichever of `1 + c` and `1 + 2c` is prime to `p`. The factor `|det T|` is divisible by every eigenvalue of `T`, and on characters of the parity in clause (ii) the eigenvalue is twice a twisted Bernoulli sum, which Voronoi's congruence ties to the Stickelberger sums. The terms `(−1)ʲ` and `χ(−1)` in `g` serve the other parity, where the Bernoulli sum vanishes with `L(χ, −j)`: they make the eigenvalue `±2`, so `det T ≠ 0` and `X ≥ 1`. The lemma is a finite-level analogue of the interpolation of Kubota–Leopoldt ℓ-adic L-functions at negative integers; no ℓ-adic L-function appears. Its user is `exists_length_shaOdd_le`.

## Not opened
- The proofs of the cited lemmas: the power-sum congruence, the trivial zeros, Hurwitz's formula, the nonvanishing, the eigenvector lemma, the determinant criterion, the Bernoulli bound, the choice of `b`, the size bound and Voronoi's congruence.
- `Matrix.det_le` in Mathlib.
