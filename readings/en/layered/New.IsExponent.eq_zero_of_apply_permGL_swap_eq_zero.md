## What this proof uses
- Standing assumptions: a field `F` with a discrete valuation `v`, written multiplicatively, whose ring of integers `𝒪` is compact, with maximal ideal `𝔭`; `q` the order of the residue field, so `q > 1`; a uniformiser `ϖ`, `v(ϖ) = exp(−1)`; an integer `𝔫`, indices `i < 𝔫`; a smooth complex representation `ρ` of `GL_𝔫(F)`. {lean New.IsExponent.eq_zero_of_apply_permGL_swap_eq_zero} {lean New.IsSmoothRep}
- Matrices: for `𝔪 < 𝔫`, `s_i` is the permutation matrix swapping `e_𝔪` and `e_i`, so `s_𝔪 = 1`; `δ` is the diagonal matrix with `ϖ⁻¹` at `𝔪` and `1` elsewhere. {lean New.permGL} {lean New.diagGL}
- Parahoric groups: `blockParahoric(c)`, for `c` a level function, is the group of the `g ∈ GL_𝔫(𝒪)` with `g_{iu} ∈ 𝔭` whenever `c(u) < c(i)`. With `min 𝔪` the map `i ↦ min(i, 𝔪)`, the Iwahori group is `blockParahoric(min 𝔫)`, `P = blockParahoric(min 𝔪)`, and `P′`, the `g ∈ P` with row `𝔪` in `𝔭` off the diagonal, is `blockParahoric` of `min 𝔪` set to `𝔫` at `𝔪`. {lean New.blockParahoric}
- Means and fixed vectors: the mean of a vector over a compact subgroup `H` of `GL_𝔫(F)`, and the space of vectors fixed by `H`. {lean New.compactMean} {lean New.levelSpace}
- Exponents (`IsExponent`): a linear form `l` on `ρ` is an exponent for a character `χ` of the diagonal torus if `l(ρ(diag h)(mean of η over I₁)) = χ(h) l(η)` for every vector `η` and dominant `h`, `I₁` the pro-`p` Iwahori group. For characters `θ_i` of `Fˣ`, the torus character of `θ` is `h ↦ ∏_i θ_i(h_i) |h_i|^(𝔫−1−i)`, `|·|` the normalised absolute value. {lean New.IsExponent} {lean New.torusChar}
- Two vectors (`exists_compactMean_and_swap_eq_sum`): let `w` be fixed by the `p ∈ P` with column `𝔪` in `𝔭` off the diagonal, `l` Iwahori-invariant, and `a_i = (q − 1) q^i l(s_i w)`. Some `y`, and some `z` fixed by `P′`, have `l(mean of y over P) = Σ_{i ≥ 𝔪} a_i` and, for `i ≥ 𝔪`, `l(s_i z) = (1 − 1/q) Σ_{i′ > i} a_{i′} + a_i`. {lean New.exists_compactMean_and_swap_eq_sum}
- The shift (`apply_swap_diagGL_mulSingle`): for an exponent `l` for the torus character of `θ` and `z` fixed by `P′`, `l(s_i δ z) = θ_i(ϖ)⁻¹ q^(𝔫−1−i) l(s_i z)` for every `i`. {lean New.IsExponent.apply_swap_diagGL_mulSingle}
- Conjugation (`conj_diagGL_mulSingle_mem_blockParahoric`): if `p ∈ P` has column `𝔪` in `𝔭` off the diagonal, then `δ⁻¹ p δ ∈ P′`. {lean New.conj_diagGL_mulSingle_mem_blockParahoric}
- The conclusion: with `l` an exponent for the torus character of `θ`, `‖θ_i(ϖ)‖` non-increasing (`‖·‖` the complex norm), `l` Iwahori-invariant and zero on the means over `P`, and `w` as above, for `j ≤ 𝔫`, if `l(s_i w) = 0` for `j ≤ i < 𝔫`, then `l(w) = 0`. {lean New.IsExponent.eq_zero_of_apply_permGL_swap_eq_zero}

## Proof
1. Induction on `j`, for all `w` at once. From `w` one builds a `w′` of the same kind with one more `l(s_i w′) = 0`; then `l(w′) = 0` and `l(w) ≠ 0` force `θ_j(ϖ) = q θ_𝔪(ϖ)`, against the order of the `θ_i`. {lean lines 528-530}
2. For `j = 0`, take `i = 𝔪`: as `s_𝔪 = 1`, `l(w) = 0`. {lean lines 531-531}
3. From `j` to `j + 1`, for `j < 𝔫`. {lean lines 532-584}
   1. Suppose `l(w) ≠ 0`. Then `𝔪 ≤ j`: otherwise `j + 1 ≤ 𝔪`, and `i = 𝔪` gives `l(w) = 0`. {lean lines 533-535}
   2. With `a_i = (q − 1) q^i l(s_i w)`, the two vectors give `y` and `z`, `z` fixed by `P′`. {lean lines 536-545}
   3. `q > 1`, so `q ≠ 0` and `q − 1 ≠ 0`. {lean lines 546-548}
   4. By the shift, `l(s_i δ z) = θ_i(ϖ)⁻¹ q^(𝔫−1−i) l(s_i z)` for every `i`. {lean lines 549-552}
   5. Put `w′ = θ_j(ϖ) δ z − q^𝔫 (1 − 1/q) w`, reading `δ z` as `ρ(δ) z`. Every `p ∈ P` with column `𝔪` in `𝔭` off the diagonal fixes `w` by assumption, and fixes `δ z` as `δ⁻¹ p δ ∈ P′` by conjugation; so it fixes `w′`. {lean lines 553-558}
   6. For `i ≥ j`, so `i ≥ 𝔪` by step 3.1, `l(s_i w′) = 0`: the `a_{i′}` with `i′ > i` vanish by hypothesis, so `l(s_i z) = a_i`; for `i = j` the two parts of `l(s_i w′)` cancel, and for `i > j` both are `0`. {lean lines 559-569}
   7. So the induction hypothesis gives `l(w′) = 0`, that is `θ_j(ϖ) l(δ z) = q^𝔫 (1 − 1/q) l(w)`. {lean lines 570-572}
   8. As `l` vanishes on the mean of `y` over `P`, `Σ_{i > 𝔪} a_i = −a_𝔪`, so, with `s_𝔪 = 1`, `l(z) = a_𝔪 / q`. {lean lines 573-577}
   9. Substituting the shift at `i = 𝔪` and this value, and dividing by `q^𝔫 (1 − 1/q) l(w) ≠ 0`, gives `θ_j(ϖ) = q θ_𝔪(ϖ)`. {lean lines 578-583}
   10. But `𝔪 ≤ j`, so `‖θ_j(ϖ)‖ ≤ ‖θ_𝔪(ϖ)‖`, while `‖θ_j(ϖ)‖ = q ‖θ_𝔪(ϖ)‖` with `q > 1` and `‖θ_𝔪(ϖ)‖ > 0`, as `θ_𝔪(ϖ)` is a unit of `ℂ`: a contradiction. {lean lines 584-584}

## About this proof
This is the descent step in its user's proof that a nonzero sorted exponent of unramified characters forces a spherical vector; this lemma itself assumes no unramifiedness. Here `l` is zero on `w` as soon as it is zero on the swapped vectors `s_i w` with `i ≥ j`. The induction raises `j` from `0`, where `l(w) = 0` is in the hypothesis (take `i = 𝔪`), to `j = 𝔫`, where the hypothesis is empty; the user takes `j = 𝔫`. In each step, the vectors `y` and `z` express `l` on the mean over `P` and on the `s_i z` through the `a_i`. The mean condition on `l` pins `l(z)`, and moving `z` by `δ` multiplies each `l(s_i z)` by `θ_i(ϖ)⁻¹` and a power of `q`. If `l(w) ≠ 0`, the new vector `w′` forces `θ_j(ϖ) = q θ_𝔪(ϖ)`, which the order of the `θ_i` rules out. Its user is `eq_zero_of_eq_zero_on_spherical`.

## Not opened
- The proofs of `exists_compactMean_and_swap_eq_sum`, `apply_swap_diagGL_mulSingle` and `conj_diagGL_mulSingle_mem_blockParahoric`.
- The definitions of the mean over a compact group, the pro-`p` Iwahori group, dominant elements and the normalised absolute value `|·|`, beyond the words above.
