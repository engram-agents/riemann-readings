## What this proof uses
- Standing assumptions: `L / E` is an extension of CM fields whose CM types agree, `E` carries Weil data and `L` contains a primitive `5040`-th root of unity; `u` runs over the finite places of `L`, `ū` is the conjugate place, and `δ(u)` is the multiplicity of `u` in the different of `L`. Hypothesis: no `u = ū` divides the relative different of `L / E`. {lean New.nonempty_weilData_of_not_dvd_differentIdeal} {lean New.FinPlace}
- Weil data on a CM field: a primitive `5040`-th root of unity; an element `ȷ` with `ȷ̄ = −ȷ`, `Im Φ_τ(ȷ) > 0` at each infinite place `τ`, `Φ_τ` being the embedding the CM type chooses at `τ`, and `(1 − ȷ⁻¹)/2` integral; and two more data, below. {lean New.WeilData}
- Weil data, continued: a finite idele `α` such that at every finite place `log v` of `ȷ α ᾱ` is the multiplicity of the place in the different (`self_dual`); and a splitting character that is `−1` at the chosen uniformiser of each finite place fixed by conjugation. {lean New.WeilData} {lean New.SplittingChar}
- Valuations: `v` is the valuation at a place, with `v(ϖ) = exp(−1)` at the chosen uniformiser `ϖ`, so `log v` of `ϖ⁻ʰ` is `h`. {lean New.uniformizer} {lean New.v_uniformizer}
- `ȷ` is nonzero, since `Im Φ_τ(ȷ) > 0`. {lean New.WeilData.j_ne_zero}
- Generator of the different: there is a finite idele `g` of `L` with `log v(g_u) = −δ(u)` at every finite place `u`. {lean New.exists_reduction_and_idele_generator}
- Conjugation and places: an embedding of CM fields commutes with conjugation; the valuation of `z̄` at `ū` is that of `z` at `u`; and the place below `ū` is the conjugate of the place below `u`. {lean New.map_star_CM} {lean New.valuation_star} {lean New.below_star}
- The different is conjugation invariant: `δ(ū) = δ(u)`. {lean New.multiplicity_star_differentIdeal}
- The different in a tower: if `u` does not divide the relative different of `L / E`, then `δ(u) = ε · δ_E(w)`, with `w` the place of `E` below `u`, `ε` the ramification index of `u` over `w` and `δ_E(w)` the multiplicity of `w` in the different of `E`. {lean New.multiplicity_differentIdeal_eq_ramificationIdx'_mul_of_not_dvd}
- Valuations up a tower: for `x` in `E`, `v_u(x) = v_w(x)^ε` at a place `u` of `L` over `w`, so `log v_u(x) = ε log v_w(x)`. {lean New.FinPlace.below}
- `ȷ` at a fixed place of `E`: at a finite place `w = w̄` of `E`, `log v_w(ȷ) = δ_E(w) − 2 log v(α_w)`. {lean New.WeilData.log_valuation_j_of_star_eq}
- Ideles from orders: a finite idele is a unit at all but finitely many places, and for finitely many integers `h(u)` (zero at the other places) there is a finite idele with component `ϖ_u⁻ʰ⁽ᵘ⁾` at each `u`. {lean New.finite_setOf_valued_val_ne_one} {lean New.exists_idele_eq_uniformizer_zpow}
- Splitting characters: `L` has a splitting character (that of `E` composed with the norm), and every splitting character is `−1` at the chosen uniformiser of a finite place fixed by conjugation. {lean New.nonempty_splittingChar_of_cmTypeOver} {lean New.Cohomology.upsilon_atUniformizer_eq_neg_one}
- CM types over `E`: the embedding the CM type of `L` chooses at an infinite place extends the one chosen at the place of `E` below it. {lean New.Φ_algebraMap_eq_Φ_comap}

## Proof
1. With `s = ȷ g`, the integer `log v(s_u) = log v_u(ȷ) − δ(u)` is the same at `u` and `ū`, and is even when `u = ū`. {lean lines 663-693}
   1. It is the same at `u` and `ū` by conjugation of `ȷ` and invariance of the different. {lean lines 668-679}
   2. If `u = ū`, the place `w` below is fixed and the hypothesis gives `δ(u) = ε · δ_E(w)`; with `log v_u(ȷ) = ε (δ_E(w) − 2 log v(α_w))` this gives `log v(s_u) = −2ε log v(α_w)`. {lean lines 680-693}
2. Fix a linear order on the finite places of `L`, which decides between `u` and `ū`. {lean lines 694-696}
3. Keep `ȷ`, build `γ` and take a splitting character of `L`; all of the Weil data but `self_dual` follow at once. {lean lines 697-720}
   1. Let `h(u)` be `(1 − log v(s_u))/2` if `u < ū` and `(−log v(s_u))/2` otherwise (integer division), so `h(u) = 0` where `s_u` is a unit, and `γ` is the idele with `γ_u = ϖ_u⁻ʰ⁽ᵘ⁾`, an idele because `h` is zero at all but finitely many places. {lean lines 697-706}
   2. `ȷ̄ = −ȷ`; `Im Φ_τ(ȷ) > 0` at each infinite place `τ` of `L`, as `Φ_τ` extends the embedding below; `(1 − ȷ⁻¹)/2` is integral; and the splitting character is `−1` as required. {lean lines 707-718}
   3. It remains to show `self_dual` for `ȷ` and `γ`, an equality of `log v`. {lean lines 719-720}
4. At `u`, `log v` of `ȷ γ γ̄` is `log v_u(ȷ) + h(u) + h(ū)`. {lean lines 721-724}
5. `h(u) + h(ū) = −log v(s_u)`: if `u ≠ ū`, exactly one of `u < ū` and `ū < u` holds and the two orders agree, and if `u = ū` the order is even; so `log v` of `ȷ γ γ̄` at `u` is `δ(u)`, which is `self_dual`. {lean lines 725-730}

## About this proof
This lemma passes Weil data from `E` up to `L`. The element `ȷ` stays as it is, and the splitting character is that of `E` composed with the norm, so the only new datum is the idele: one needs `γ` with `log v(ȷ γ γ̄) = δ(u)` at every finite place `u` of `L`. With `s = ȷ g`, `g` a generator of the different, this asks that `h(u) + h(ū)` be `−log v(s_u)`, where `ϖ_u⁻ʰ⁽ᵘ⁾` is the component of `γ`. At a pair `u ≠ ū` of places, any split of that integer between the two places works, and the auxiliary order gives the leftover `1`, when that integer is odd, to one of them. At a place `u = ū` the sum is `2h(u)`, so `log v(s_u)` must be even, and this is where the hypothesis enters: no such place divides the relative different, so the different of `L` there is `ε` times that of `E`, and `self_dual` for `E` makes the order even. Its user, a step of degree `p` for a Galois character (`exists_isStepOfLocalChar`), gets the hypothesis from the symmetrised character killing the inertia groups at the places fixed by conjugation.

## Not opened
- The proofs of the different in a tower, of the generator of the different and of the splitting character of `L`.
- The definitions of the different, the valuations and the chosen uniformisers, beyond the words above.
