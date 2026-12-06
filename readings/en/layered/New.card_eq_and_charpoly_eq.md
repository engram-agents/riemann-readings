## What this proof uses
- Standing assumptions: a number field `E` inside `Ω`, the fixed algebraic closure of `ℚ`; a normed field `K` and a normed field `L` over `K`; a finite set `I`; an integer `h ≥ 1`. {lean New.card_eq_and_charpoly_eq} {lean New.Ω}
- Most Frobenii: a Frobenius datum `D` is a place `w` of `E` of prime norm, a place of `Ω` over it and a geometric Frobenius element `s_D` there. A set `A` of data contains most Frobenius data if each nonempty open `V ⊆ Gal(Ω/E)` has a nonempty open part `O` such that, for almost all `w`, `A` contains every datum at `w` with `s_D ∈ O`. {lean New.mostFrobenii} {lean New.FrobeniusDatum}
- Free integers: `ε_1, …, ε_h` are free if two vectors `α`, `α′` of natural numbers with `Σ α_i = Σ α′_i ≤ (h + 1)^2` and `Σ α_i ε_i = Σ α′_i ε_i` are equal. Free integers are distinct. {lean New.HasNoSmallRelations} {lean New.HasNoSmallRelations.injective}
- Power minors: for a square matrix `Y` indexed by `I` and `l ≥ 0`, the `l`-minors of `Y` are the `l × l` minors of the matrix with rows indexed by `I × I` whose column `j < l` lists the entries of `Y^j`. An algebra map applied entrywise commutes with them. {lean New.powMinor} {lean New.map_powMinor}
- Variables: the matrix of the variables `X_{uu′}`, evaluated at the entries of a matrix `Y`, is `Y`. {lean New.mvPolynomialX_map_eval_uncurry} {lean New.mvPolynomialX_map_aeval_uncurry}
- Density: if most Frobenius data `D` satisfy a property of `s_D`, the property holds on a dense subset of `Gal(Ω/E)`. Conversely, if each nonempty open set contains a nonempty open set on which a property holds, it holds at `s_D` for most Frobenius data. {lean New.dense_of_mostFrobenii} {lean New.eventually_mostFrobenii_of_open}
- Killing polynomials: let `ψ` be a `K`-algebra map from the matrices over `K` to those over `L`. If a nonzero polynomial over `K` of degree less than `l` kills `Y`, the `l`-minors of `ψ(Y)` vanish. {lean New.powMinor_eq_zero_of_aeval_eq_zero}
- Characteristic polynomials: with `ψ` as above, if `|I| = h`, `P` is monic of degree `h` and kills `Y`, and some `h`-minor of `ψ(Y)` is nonzero, then `P` is the characteristic polynomial of `Y`. {lean New.charpoly_eq_of_powMinor_ne_zero}
- Weights from minors: if `ε_1, …, ε_h` are distinct, each a value of `c : I → ℤ`, and the `(h + 1)`-minors of `diag(T^c)`, diagonal with entries `T^(c(u))`, `u ∈ I`, over `L[T, T⁻¹]`, vanish, then `c = ε ∘ σ` for some onto `σ : I → {1, …, h}`. {lean New.exists_surjective_comp_eq_of_powMinor_diagonal_eq_zero}
- Blocks: let `ε` be free, `σ : I → {1, …, h}` onto, `Z ∈ GL_I(L)` and `l ≤ h + 1`, with the `l`-minors of `diag(T^(ε∘σ)) Z` vanishing. Then `h < l`, and for `u ≠ u′` with `σ(u) = σ(u′)`, `Z⁻¹` has entry `0` at `(u, u′)` and equal entries at `(u, u)`, `(u′, u′)`. {lean New.HasNoSmallRelations.lt_of_powMinor_eq_zero} {lean New.HasNoSmallRelations.inv_apply_eq_zero_and_eq_of_powMinor_eq_zero}
- Diagonal spans: if `Q ∈ GL_I(L)`, `ψ(Y) = Q Y Q⁻¹` and a `K`-subspace `W` contains every diagonal matrix, then for any `u`, `u′` the `ψ(Y)`, `Y ∈ W`, do not all have entry `0` at `(u, u′)` and equal entries at `(u, u)`, `(u′, u′)`. {lean New.not_forall_conj_entries_of_diagonal_mem}
- The conclusion: for `ρ`, `P_D`, `ε`, `c` and `Q` as in the statement, `|I| = h` and `P_D` is the characteristic polynomial of `ρ(s_D)` for most Frobenius data `D`. {lean New.card_eq_and_charpoly_eq}

## Proof
1. Put `ψ(Y) = Q Y Q⁻¹`, over `L`. For each `l`, the `g` at which the `l`-minors of `ψ(ρ(g))` all vanish form a closed set, as `ρ` is continuous. {lean lines 425-435}
2. If the `l`-minors of `ψ(ρ(g))` vanish for all `g` near some `y`, the `l`-minors of `diag(T^c) ψ(ρ(y))` vanish: apply the hypothesis on `Q` to the polynomial `Y ↦` (an `l`-minor of `Y Q⁻¹ ψ(ρ(y))`), translating `g` near `y` to `g y⁻¹` near `1`. {lean lines 436-451}
3. For most `D`, `P_D` is monic, so nonzero, of degree `h < h + 1` and kills `ρ(s_D)`, so the `(h + 1)`-minors of `ψ(ρ(s_D))` vanish. By density the zero set is dense, and it is closed, so the minors vanish at every `g`; by step 2, those of `diag(T^c) ψ(ρ(y))` vanish for every `y`. {lean lines 452-460}
4. At `y = 1`, where `ψ(ρ(1)) = 1`, by weights from minors, `c = ε ∘ σ` with `σ` onto, as free integers are distinct. {lean lines 461-463}
5. `σ` is one-to-one, so `|I| = h`. {lean lines 464-476}
   1. If `σ(u) = σ(u′)` with `u ≠ u′`, then by diagonal spans some `ψ(Y)`, `Y` in the `K`-span of the `ρ(g)`, has a nonzero entry at `(u, u′)` or unequal entries at `(u, u)`, `(u′, u′)`. {lean lines 467-470}
   2. But blocks, for each `g`, with `Z = ψ(ρ(g⁻¹))` and `l = h + 1`, by step 3 at `g⁻¹`, give each `ψ(ρ(g))` entry `0` at `(u, u′)` and equal entries at `(u, u)`, `(u′, u′)`, and these linear conditions pass to the span. {lean lines 471-475}
   3. So `σ` is a bijection, and `|I| = h`. {lean lines 476-476}
6. For most `D`, some `h`-minor of `ψ(ρ(s_D))` is nonzero, so `P_D` is the characteristic polynomial of `ρ(s_D)`. {lean lines 477-490}
   1. Let `V` be open and nonempty, `y ∈ V`, and `S` the closed set where the `h`-minors vanish. If `V ⊆ S`, step 2 at `y` and blocks with `l = h` give `h < h`; so `V` minus `S` is a nonempty open part of `V`, and density gives the claim. {lean lines 480-487}
   2. As `|I| = h`, characteristic polynomials makes `P_D` the characteristic polynomial of `ρ(s_D)` for these `D`. {lean lines 488-490}

## About this proof
This turns a condition of polynomial equations near `1` into the rank and the characteristic polynomials of Frobenius. Power minors measure linear dependence among the powers of a matrix: `P_D` of degree `h` makes the `(h + 1)`-minors vanish at the Frobenius elements, hence everywhere, and the hypothesis on `Q` carries this to the torus `diag(T^c)`, where free weights force exactly `h` distinct weights, each once. A nonzero `h`-minor at most Frobenius elements then pins `P_D` as the characteristic polynomial. Its user is `card_eq_and_eventually_charpoly_eq_of_hasNoSmallRelations`.

## Not opened
- The proofs of the lemmas named above.
- The definitions of Frobenius data, places of prime norm and the Galois topology, beyond the words above.
