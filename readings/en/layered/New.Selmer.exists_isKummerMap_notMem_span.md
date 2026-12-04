## What this proof uses
- Standing assumptions: a prime `ℓ`; a CM field `E` in the algebraic closure `Ω` of `ℚ`, with a primitive `5040`-th root of unity and at least four infinite places; `F` its maximal real subfield; `ν > 0`, `e ∈ ℕ`, and `G_ν` the subgroup of `Gal(Ω/E)` fixing the `ℓ^ν`-th roots of unity. {lean New.Selmer.exists_isKummerMap_notMem_span} {lean New.CMFieldWithRoot5040}
- Split data: a Frobenius datum is a finite place of `E` of prime norm, a place of `Ω` above it and a geometric Frobenius element there; it is `ν`-split if its place is not above `ℓ` and its Frobenius element fixes the `ℓ^ν`-th roots of unity. {lean New.Selmer.IsNuSplitPlace} {lean New.FrobeniusDatum}
- Kummer maps: `ψ : Gal(Ω/E) → ℤ/ℓ^ν` is a Kummer map of exponent `e` for `x` off `T` if, read through `s ↦ (b ↦ b s / ℓ^ν)`, it is the restriction of a relation `y` off `T` over `F`, in the setting of `x` (local conditions at the family primes), for `ℤ/ℓ^ν` with `Gal(Ω/F)` acting by `cyc⁺^(−e)`, a variant of `cyc` equal to `1` at complex conjugations. {lean New.Selmer.IsKummerMap}
- Relations: `y` is locally constant on `Gal(Ω/F)`, zero off the image of `G_ν` and a homomorphism on it, with `y(g u g⁻¹) = cyc(g) y(u) ∘ g⁻¹`; it is unramified outside `T` and satisfies a reciprocity law at families of distinct split primes outside `T`. {lean New.RelationSetting.IsRelation}
- Kummer reductions: the span over `ℤ/ℓ` of the reductions `ψ mod ℓ : G_ν → ℤ/ℓ` of the Kummer maps of exponent `e` for `x` off `T`; the family primes are the primes of `F` above `ℓ` or below an `x_i`. {lean New.Selmer.kummerReductions} {lean New.Selmer.reductionModL} {lean New.Selmer.familyPrimes}
- Many reductions (7.3.254): for `ν > 0`, `E` with at least four infinite places and `ν`-split `x_i` above distinct primes of `F`, some finite `T` containing the family primes has Kummer reductions of dimension greater than `#I`. {lean New.Selmer.exists_card_lt_finrank_kummerReductions}

## Proof
1. Take the finite set `T` of 7.3.254: it contains the family primes, and its Kummer reductions span a space of dimension greater than `#I`. {lean lines 161-163}
2. Suppose instead that every Kummer map off every such `T` reduces into the span of the `v_i`. Then the span of their reductions off `T` lies in that span too. {lean lines 164-167}
3. The span of the `#I` maps `v_i` is finite-dimensional, of dimension at most `#I`, so the Kummer reductions off `T` have dimension at most `#I`, against step 1. {lean lines 168-170}

## About this proof
This is a counting argument on top of 7.3.254. That theorem makes the Kummer reductions off a suitable `T` too many to fit in a space spanned by `#I` maps, so whatever maps `v_i` are given, one Kummer map escapes their span. Its user, 7.3.308, uses the escaping map to choose the next entry of a triangle of primes.

## Not opened
- The proof of 7.3.254.
- The definitions of relations, the Kummer setting, the reciprocity law and Frobenius data, beyond the words above.
