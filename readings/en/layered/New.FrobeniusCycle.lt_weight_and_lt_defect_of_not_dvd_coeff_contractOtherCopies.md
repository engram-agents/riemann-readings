## What this proof uses
- Standing assumptions: a domain `O` of characteristic `0` where `p` is not a unit; a Frobenius cycle `T` with `L ≥ 1` letters, in `ℤ/L`, over a local ring `W`, a prime `p`, `w ∈ O` with `w² = p`, residue field of size `P^L`, `P ≥ 5` a power of `p`; forms with `K` variables and degree `θ` per letter, given by their coefficients `h`, on which `g ∈ GL_K(W)` acts by `ρ(g)`. {lean New.FrobeniusCycle} {lean New.FrobeniusCycle.letterRep} {lean New.Exponents} {lean New.FrobeniusCycle.P}
- The hypotheses: an index `λ` with `1 ≤ λ < K`, rows counted from `0`, and a natural `ℓ` with `L θ K (ℓ + 2) ≤ P^ℓ` and `ℓ ≤ L`. {lean New.FrobeniusCycle.lt_weight_and_lt_defect_of_not_dvd_coeff_contractOtherCopies}
- Invariant forms: linear forms `I_i` over `O` on polynomials in a `K × K` matrix, one for each letter `i`, each invariant under conjugation, through the `i`-th embedding, by the Levi subgroup of the blocks of sizes `λ` and `K − λ`. {lean New.Average.conjSubst} {lean New.twoBlock}
- The contraction: for a copy `j`, `g` and a monomial `γ`, `C_j(γ)` is the entry `γ` of the vector obtained from `ρ(g) h` by the substitution for `λ` and `ℓ` at `L` generic matrices conjugated by `g` and applying `I_i` in every copy `i ≠ j`, a polynomial in the generic matrix of the copy `j`. {lean New.FrobeniusCycle.contractOtherCopies}
- Row weight and defect: the row weight of a monomial `α` in a `K × K` matrix is its degree in row `λ` minus its degree in row `λ − 1`; the defect of `γ` at a letter is its weighted degree for the root `(λ − 1, λ)`; and `c* = 3 K c` for a natural `c`. {lean New.rootVector} {lean New.FrobeniusCycle.defectWeight} {lean New.defectThreshold}
- Weight and defect in one copy (3.6.336): under the standing assumptions and the hypotheses, if `w^c` does not divide the coefficient of `α` in `C_j(γ)`, then the row weight of `α` divided by `P^ℓ` is within `c*` of the defect of `γ` at the letter `j + ℓ`. {lean New.FrobeniusCycle.abs_weight_div_sub_defect_le}
- The conclusion (3.6.337): if `w^c` does not divide the coefficient of `α` in `C_j(γ)`, then (a) a defect of `γ` at the letter `j + ℓ` above `3 c*` gives a row weight of `α` above `2 c* P^ℓ`, and (b) a row weight of `α` above `2 c* P^ℓ` gives that defect above `c*`. {lean New.FrobeniusCycle.lt_weight_and_lt_defect_of_not_dvd_coeff_contractOtherCopies}

## Proof
1. As `P ≥ 5 > 1`, `P^ℓ > 0`, so the row weight of `α` is above `2 c* P^ℓ` exactly when its quotient by `P^ℓ` is above `2 c*`. {lean lines 441-445}
2. Weight and defect in one copy puts that quotient between the defect minus `c*` and the defect plus `c*`. {lean lines 446-447}
3. So a defect above `3 c*` makes the quotient above `2 c*`, which is (a), and a quotient above `2 c*` makes the defect above `c*`, which is (b), both by linear arithmetic. {lean lines 448-449}

## About this proof
This lemma turns the comparison of weight and defect in one copy into the two implications that the averaging map needs. Its users are in the same file. The averages vanish on monomials of row weight above `2 c* P^ℓ`, and part (a) shows that, modulo `w^c`, such monomials are all that remain in the copy `j` of a term of defect above `3 c*`; `partialAverage_univ_mulVec_mem_defectConditions` uses it. Part (b) gives a defect above `c*` for each monomial `α` whose coefficient survives modulo `w^c` and has row weight above `2 c* P^ℓ`; `pow_dvd_pairing_partialAverage_insert_sub` uses it to make each term of the coefficient of `α` in the conjugate divisible by `w^c`.

## Not opened
- The proof of weight and defect in one copy.
- The definitions of the substitution, the contraction, the root vector and the defect weights, beyond the words above.
