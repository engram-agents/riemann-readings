## What this proof uses
- Standing assumptions: `O^♭` is the tilt of the ring of integers `O_C` of `C_p`, the inverse limit of `O_C/p` along `y ↦ y^p`, and `𝔪` its maximal ideal. `S` is a commutative `O^♭`-algebra that is perfect, one on which `y ↦ y^p` is bijective, and `N` an `O^♭`-module; `φ : b → d` is a map of perfect `S`-algebras, `a` a perfect `S`-algebra and `n` a degree. {lean New.Variety.exists_tensorPush_ne_zero_and_dvd_total} {lean New.Period.OFlat} {lean New.Variety.MaxIdealFlat} {lean New.Variety.PerfectAlg}
- Relative classes: for an `S`-module `Q`, `H^m_φ(Q)` is the degree-`m` cohomology, over perfect `S`-algebras `D`, of `D ↦ ℤ[Hom(b, D)]/ℤ[maps that factor through φ]` with coefficients `D ↦ Q ⊗_S D ⊗ N ⊗ 𝔪`, the last two tensors over `O^♭`. An `S`-linear `u : Q → Q′` pushes classes forward, additively in `u` and compatibly with composition. {lean New.Variety.relFreeAbOfHom} {lean New.Variety.perfectAlmostCoeff} {lean New.Variety.tensorPush} {lean New.Variety.tensorPush_comp}
- The hypotheses: `z ≠ 0` is a class in `H^n_φ(a)`, and `H^m_φ(E) = 0` for every `m < n` and every perfect `S`-algebra `E`. {lean New.Variety.exists_tensorPush_ne_zero_and_dvd_total}
- `p` is zero: `p = 0` in every `O^♭`-algebra. {lean New.Variety.natCast_eq_zero_of_algebra_oFlat}
- Perfect rings: a perfect ring is reduced, and if `p = 0` in a perfect `S`, the tensor product over `S` of two perfect `S`-algebras is perfect. {lean New.Variety.isReduced_of_perfectRing} {lean New.Variety.perfectRing_tensor}
- Torsion-free: for a reduced commutative `O^♭`-algebra `R`, `𝔪 ⊗ R` is a torsion-free `O^♭`-module. {lean New.Variety.MaxIdealTensor.isTorsionFree_of_isReduced}
- Injectivity on classes: for the cohomology of any functor `K` with coefficients `Q ⊗_S Φ`, let `Q → Q′ → Q″ → 0` be exact via `S`-linear `u`, `v`, with `u ⊗ Φ(D)` injective for every object `D`. If the classes with coefficients `Q″ ⊗ Φ` vanish in every degree `m < n`, pushing forward along `u` is injective in degree `n`. {lean New.Variety.eq_of_tensorPush_eq}
- Maximal relation: among the relations `f, g ↦ ψ(f) ∣ ψ(g)` on `a`, over the maps `ψ : a → B` of `S`-algebras, `B` perfect, along which `z` stays nonzero, one is maximal for implication. {lean New.Variety.exists_maximal_tensorPush_ne_zero}
- Blow-up charts: if `p = 0` in a perfect `S` and `f, g` lie in a perfect `S`-algebra `B`, there are perfect `S`-algebras `B₁`, `B₂`, `B₀`, maps `i₁ : B → B₁`, `i₂ : B → B₂` of `S`-algebras and an `S`-linear `j : B₁ × B₂ → B₀` with `i₁(g) ∣ i₁(f)`, `i₂(f) ∣ i₂(g)`, `B → B₁ × B₂ → B₀ → 0` exact, and the first map injective after `⊗_S D` for every perfect `D`. {lean New.Variety.exists_perfect_blowup_charts}

## Proof
1. Take `ψ : a → B` keeping `z` nonzero, with maximal relation. If `z` stays nonzero along `i ∘ ψ`, `i : B → E` with `E` perfect, the relation of `i ∘ ψ` contains that of `ψ` (`i` keeps divisibility), so by maximality `i(ψ f) ∣ i(ψ g)` forces `ψ f ∣ ψ g`; fix `f`, `g` in `a`. {lean lines 679-685}
2. Take the blow-up charts `i₁`, `i₂`, `j` of `(ψ f, ψ g)`, as `p = 0` in `S`: so `i₁(ψ g) ∣ i₁(ψ f)` and `i₂(ψ f) ∣ i₂(ψ g)`. Let `k = (i₁, i₂) : B → B₁ × B₂`. {lean lines 686-690}
3. For every perfect `D`, `k` stays injective on `D ⊗ N ⊗ 𝔪`. Tensored with `D` and the flat `𝔪`, the charts' sequence stays exact and injective on the left, its last term torsion-free (`B₀ ⊗ D` is perfect, so reduced), so flat over `O^♭`; so tensoring with `N` keeps it injective. {lean lines 691-717}
4. If `z` died along both `i₁ ∘ ψ` and `i₂ ∘ ψ`, it would die along `k ∘ ψ`, their sum into `B₁ × B₂`, and so along `ψ` by step 3, injectivity on classes and `H^m_φ(B₀) = 0` for `m < n`. So it lives along one chart, where step 1 gives `ψ g ∣ ψ f` or `ψ f ∣ ψ g`. {lean lines 718-728}

## About this proof
Zorn's lemma, inside the maximal relation, supplies a divisibility relation that keeps the class alive and is maximal; such a relation is already total. Blowing up a pair `(f, g)` gives two charts, with `g ∣ f` on one and `f ∣ g` on the other, and the class cannot die on both, because vanishing below degree `n` makes pushing into the pair of charts injective. Its one user is v-descent for these coefficients: when `p^♭` kills `N`, a map of perfect `O^♭`-algebras onto on points in tilts of tests is a cover.

## Not opened
- The proofs of the maximal relation, the blow-up charts and injectivity on classes.
- Mathlib's flatness of torsion-free modules over a Bézout domain and its tensor-exactness lemmas, and the definitions of `O^♭` and of the cohomology of functors, beyond the words above.
