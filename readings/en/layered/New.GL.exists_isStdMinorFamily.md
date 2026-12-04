## What this proof uses
- Standing assumptions: a type `Φ` of colours, finite types `V` of rows and `J` of columns, row colours `c : V → Φ`, and for each column `j` a colour `τ_j` and a height `h_j`. {lean New.GL.exists_isStdMinorFamily}
- The conclusion: some finite type `ι` and fillings `I_i`, `i ∈ ι`, form a standard family. {lean New.GL.exists_isStdMinorFamily} {lean New.GL.IsStdMinorFamily}
- Fillings and minors: a filling (`ColouredTableau`) gives each column `j` an `h_j`-tuple of rows of colour `τ_j`. The minor of an `h`-tuple of rows is the determinant of the `h × h` matrix of the variables `A(v, s)` on those rows and the first `h` columns; the minor product of a filling is the product over the columns of their minors. {lean New.GL.ColouredTableau} {lean New.minor} {lean New.GL.minorProduct} {lean New.MatrixPoly}
- Weights: `columnWeight τ h` takes at `(φ, i)` the number of columns of colour `φ` with height above `i`. The semi-invariants of weight `l` (`nabla`) are the polynomials `g` with `g(AU) = ∏_{φ,i} U_{φ,ii}^{l(φ,i)} g(A)` for generic upper triangular `U_φ`, one per colour, where `(AU)(v, s) = Σ_{i ≤ s} A(v, i) U_{c(v)}(i, s)`. {lean New.GL.columnWeight} {lean New.nabla} {lean New.borelMul}
- Standard families (`IsStdMinorFamily`): over every commutative ring the minor products of the family are linearly independent, and their span contains the semi-invariants of weight `columnWeight τ h`; a third field is the character (next line). {lean New.GL.IsStdMinorFamily}
- The character (`IsStdMinorFamily.character`): if `φ` is the only colour and `σ` numbers the rows by `Fin D`, then for `z` on the rows the sum over the family of the products of `z` over the entries, times the alternant of the zero weight, is the alternant of `u ↦ columnWeight τ h (φ, u)`, both at `z ∘ σ`. {lean New.GL.IsStdMinorFamily}
- Alternants: for `z ∈ ℂ^D` and `l : ℕ → ℕ`, `Δ_l(z) = det(z_u^(l(D − 1 − s) + s))` over `0 ≤ u, s < D` if `l(D) = 0`, and `0` otherwise. {lean New.GL.alternant}
- Interlacing exponents: `interlacing l` is the finite set of the `γ` with `γ(i) ≤ l(i) − l(i + 1)` for all `i`; for antitone `l` these are the `γ` such that `l − γ` interlaces `l`. {lean New.GL.interlacing}
- Bordering (`exists_bordering`): for a row `ω` and `γ` interlacing the weight at colour `c(ω)`, some heights `h′` have the column weight of `h` lowered by `γ` at that colour. Each filling `I` of heights `h′` by the other rows lifts to a filling `K` of heights `h` (next line). {lean New.GL.exists_bordering}
- The lift `K` (`exists_bordering`): over every commutative ring, the minor product of `K`, expanded in the variables of row `ω`, has no monomial above the one of exponent `γ` in the column order, and its coefficient there is the minor product of `I`; the entries of `K` are those of `I` and `|γ|` copies of `ω`. {lean New.GL.exists_bordering} {lean New.GL.rowExpansion} {lean New.GL.HasLeadingTerm}
- Independence by leading terms (`linearIndependent_of_hasLeadingTerm`): polynomials `p_{γ,i}` with leading coefficients `q_{γ,i}` at the monomials of exponent `γ` in row `ω`, for distinct `γ` in a finite set, are linearly independent if for each `γ` the `q_{γ,i}` are. {lean New.GL.linearIndependent_of_hasLeadingTerm}
- Spanning by leading terms (`nabla_le_span_of_hasLeadingTerm`): semi-invariants `p_{γ,i}` of weight `l` as above, for `γ` interlacing the weight at colour `c(ω)`, span all of weight `l` if for each `γ` the `q_{γ,i}` span those of weight `l` lowered by `γ` in the other rows. {lean New.GL.nabla_le_span_of_hasLeadingTerm}
- Minor products as semi-invariants (`minorProduct_mem_nabla`): the minor product of a filling of heights `h` has weight `columnWeight τ h`. {lean New.GL.minorProduct_mem_nabla}
- No rows (`exists_isStdMinorFamily_of_isEmpty`): the one empty filling is standard if all heights are `0`, and the empty family otherwise. {lean New.GL.exists_isStdMinorFamily_of_isEmpty}
- Expanding an alternant (`alternant_succ`): for antitone `l` and an index `u`, `Δ_l(z) = (−1)^u ∏_{v ≠ u} (z_v − z_u) Σ_{γ ∈ interlacing l} z_u^|γ| Δ_{l − γ}(z′)`, with `z′` the other `D` variables. {lean New.GL.alternant_succ}

## Proof
1. Induct on the number of rows. With no rows, the empty case gives the family. {lean lines 815-817}
2. Otherwise fix a row `ω`. For each `γ` interlacing the weight at colour `c(ω)`, bordering gives heights `h′(γ)` and lifts of the fillings of heights `h′(γ)` by the other rows. {lean lines 818-828}
3. There are fewer other rows, so the induction gives a standard family `I_γ` of heights `h′(γ)` for them. {lean lines 829-836}
4. The family is the lifts of the `I_γ(i)`, over the pairs `(γ, i)`. Their leading terms make them independent, since each `I_γ` is. {lean lines 837-840}
5. The lifts are semi-invariants of weight `columnWeight τ h`, so their leading terms make them span, since each `I_γ` spans at the weight of `h′(γ)`. {lean lines 841-843}
6. For the character, the colour is `c(ω)`, `D ≥ 1`, and only `γ = 0` interlaces the zero weight. Expand both alternants at the index of `ω`; the factor `± ∏ (z_v − z_ω)` is common. {lean lines 844-857}
7. For each `γ`, the identity for `I_γ` on the other rows, times `z_ω^|γ|` (a lift adds `|γ|` copies of `ω`), is the `γ` term of both sides, since the weight lowered by `γ` is that of `h′(γ)`. {lean lines 858-877}

## About this proof
This is an existence form of the standard basis theorem for Schur modules (Akin–Buchsbaum–Weyman), for products of minors whose rows carry colours. It removes one row `ω` at a time. A semi-invariant, expanded in the variables of `ω`, has its leading exponents `γ` among those interlacing the weight, and bordering lifts a standard family of the lowered weight on the other rows to one whose leading terms are those `γ`. Leading terms then give independence and spanning, and the alternant expansion in the variable of `ω` gives the character, term by term in `γ`. The index type is not identified with the semistandard tableaux. Its users are `exists_isTableauBasis`, with one colour, and `nabla_le_span_nablaBasis_mul_detPow`, which uses the spanning.

## Not opened
- The proofs of bordering, of independence and spanning by leading terms, of the alternant expansion and of the empty case.
- The definitions of the column order, of leading terms and of the expansion in one row, beyond the words above.
