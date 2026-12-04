## What this proof uses
- Standing assumptions: topological groups `Γ`, Hausdorff with its Borel sets, and `G`, Hausdorff, non-archimedean and weakly locally compact; a continuous homomorphism `j : Γ → G`, written `g ↦ j(g)`; a subgroup `H` of `Γ`; sets `C`, `X` in `G`; a compact open subgroup `K` of `Γ`; Haar measures `μ` on `Γ` and `ν` on `H`. {lean New.IsInvariantDistribution.eq_zero_of_isImage}
- Test functions: the locally constant complex functions of compact support, on `G` or on `Γ × G`. {lean New.TestFunction}
- The hypotheses: `I` is an invariant distribution on `C`; `X` is a slice of `C` for `H`; the `μ`-integral of `Ψ(·, y)` over `Γ` is `0` for each `y ∈ X`; and `f` is an image of `Ψ`. The conclusion: `I(f) = 0`. {lean New.IsInvariantDistribution.eq_zero_of_isImage}
- Invariant distributions (`IsInvariantDistribution`): `I` is a linear form on the test functions on `G` with `I(x ↦ f(j(a)⁻¹ x j(a))) = I(f)` for every `a ∈ Γ`, and `I(f) = 0` for every `f` vanishing on `C`. {lean New.IsInvariantDistribution} {lean New.TestFunction.conjugate}
- Slices (`IsSlice`): `H` and `C` are closed; `C` is the set of the `j(g) y j(g)⁻¹` with `g ∈ Γ`, `y ∈ X`; for `y ∈ X`, `j(g)⁻¹ y j(g)` lies in `X` exactly when `g ∈ H`; and points of `C` near a point of `X` are conjugate into `X` by elements of `Γ` in any given neighbourhood of `1`. {lean New.IsSlice}
- Images (`IsImage`): `f` is an image of a test function `Ψ` on `Γ × G` if `f(j(g) y j(g)⁻¹)` is the `ν`-integral of `Ψ(g h, j(h)⁻¹ y j(h))` over `h ∈ H`, for all `g ∈ Γ` and `y ∈ X`. {lean New.IsImage} {lean New.fibreIntegral}
- Values on images (`exists_linearMap_eq_of_isImage`): for `I` an invariant distribution on `C` and `X` a slice, some linear form `Λ` on the test functions on `Γ × G` has `Λ(Ψ) = I(f)` whenever `f` is an image of `Ψ`. {lean New.IsInvariantDistribution.exists_linearMap_eq_of_isImage}
- Images exist: for `X` a slice, every test function on `Γ × G` has an image. {lean New.IsSlice.exists_isImage}
- Translated images: for `a ∈ Γ`, if `f` is an image of `Φ` and `Φ′(g, y) = Φ(a⁻¹ g, y)` for all `g`, `y`, then `x ↦ f(j(a)⁻¹ x j(a))` is an image of `Φ′`. {lean New.IsImage.conjugate}
- The zero image: for `X` a slice, if `Φ` vanishes on `Γ × X`, then `0` is an image of `Φ`. {lean New.IsSlice.isImage_zero}
- Uniqueness of Haar measure, with a parameter: for `K` compact open and `μ` a Haar measure, a linear form `Λ` on the test functions on `Γ × G` that is invariant under left translations in the first variable and kills the test functions vanishing on `Γ × X` has `Λ(Ψ) = 0` whenever the `μ`-integral of `Ψ(·, y)` is `0` for each `y ∈ X`. {lean New.TestFunction.map_eq_zero_of_integral_eq_zero}

## Proof
1. Values on images give `Λ` with `Λ(Φ) = I(φ)` whenever `φ` is an image of `Φ`. {lean lines 574-574}
2. `Λ` is invariant under left translations: if `Φ′` is the translate of `Φ` by `a`, take an image `φ` of `Φ`; its conjugate by `j(a)` is an image of `Φ′`, so `Λ(Φ′)` is `I` of that conjugate, which is `I(φ) = Λ(Φ)`. {lean lines 575-578}
3. `Λ` kills the test functions vanishing on `Γ × X`, as `0` is then an image and `I(0) = 0`. {lean lines 579-580}
4. So `I(f) = Λ(Ψ)`, which is `0` by uniqueness of Haar measure, with a parameter, applied with the invariance of step 2, the vanishing of step 3 and the vanishing integrals of `Ψ`. {lean lines 581-582}

## About this proof
This is the descent to a slice, Step 2 of the file: an invariant distribution `I` on `C` kills every image of a test function `Ψ` whose integrals over `Γ` vanish at each point of the slice `X`. The point is that `Ψ ↦ I(image of Ψ)` is a well-defined linear form `Λ` on `Γ × G`. Conjugation invariance of `I` makes `Λ` invariant under left translations in the first variable, and `Λ` sees only the values on `Γ × X`. Uniqueness of Haar measure, applied with `y ∈ X` as a parameter, then gives `Λ(Ψ) = 0`, since the integrals of `Ψ` over `Γ` vanish at each such `y`. Its user is the vanishing on test functions cuspidal at a split place, `eq_zero_of_coprime_factors`, which applies it to the block locus of coprime factors.

## Not opened
- The proofs of values on images, of the existence of images, of translated images, of the zero image and of uniqueness of Haar measure, with a parameter.
- The definitions of the translation action behind conjugation on test functions, of Haar measures, and of non-archimedean and weakly locally compact groups, beyond the words above.
