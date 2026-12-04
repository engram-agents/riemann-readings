## What this proof uses
- Standing assumptions: a prime `d ≡ 7 mod 8`, `K = ℚ(√−d)` and a CM lattice `C` for `K`; a prime `p` with a fixed `p`-adic place `ι_p : ℂ → ℂ_p`; `𝒪` the valuation ring of `ℂ_p`; series are in the variable `z`, and "integral" means with coefficients in `𝒪`, read as a series over `ℂ_p` with the same coefficients. {lean New.CMLattice.exists_rescale_piPrime_formalParam_eq} {lean New.valRingCp} {lean New.seriesToCp} {lean New.coeff_seriesToCp} {lean New.constantCoeff_seriesToCp}
- The numbers of `p`: `q_p` is `p²` if `(p/d) = −1` and `p` otherwise; `π_p` is `√−d` if `p = d` and `p` otherwise, an integer of `K`, read in `𝒪` through `ι_p`. {lean New.primeNorm} {lean New.piPrime} {lean New.piPrime_mem_quadInt} {lean New.piPrimeInt} {lean New.coe_piPrimeInt}
- Parts: the part of a series `f` in degrees `≡ r` mod `m` keeps its coefficients in those degrees and puts `0` elsewhere. Taking it twice changes nothing, and it commutes with `f ↦ f(sz)` for a scalar `s`. {lean New.congruencePart} {lean New.coeff_congruencePart} {lean New.congruencePart_congruencePart} {lean New.congruencePart_rescale}
- Series rules: `f(sz)` has the constant term of `f`; for a series `S` with `S(0) = 0`, `f(S)` has the constant term of `f`, and its linear coefficient is that of `f` times that of `S`. {lean New.constantCoeff_rescale} {lean New.constantCoeff_subst_eq} {lean New.coeff_one_subst}
- Generators: a series `S = z + ⋯` generates a ring `B` of series over `ℂ_p` if `B` consists exactly of the `g(S)` with `g` integral. Then `S ∈ B`, `f ↦ f(S)` is injective, and if `S(sz) ∈ B`, `B` is stable under `f ↦ f(sz)`. {lean New.IsSeriesGenerator} {lean New.IsSeriesGenerator.generator_mem} {lean New.IsSeriesGenerator.subst_injective} {lean New.IsSeriesGenerator.rescale_mem}
- The ring `𝒪[[y]]`: the series `g(y)` with `g` integral, where `y` is the `p`-adic Taylor series of the translated second coordinate of `C`; `y` generates it, and `y(αz) ∈ 𝒪[[y]]` for `α` an integer of `K`. {lean New.CMLattice.integralSeriesRing} {lean New.CMLattice.isSeriesGenerator_translatedY} {lean New.CMLattice.rescale_translatedY_mem_of_mem_quadInt}
- The formal parameter: `T` is the part of `y` in degrees `≡ 1` mod `q_p − 1`. It has `T(0) = 0` and linear coefficient `1`, and it generates `𝒪[[y]]`; parts in degrees `≡ r` mod `q_p − 1` commute with `f ↦ f(T)`. {lean New.CMLattice.formalParam} {lean New.CMLattice.isSeriesGenerator_formalParam} {lean New.CMLattice.constantCoeff_formalParam} {lean New.CMLattice.coeff_one_formalParam} {lean New.CMLattice.mem_integralSeriesRing_iff_exists_subst_formalParam} {lean New.CMLattice.congruencePart_subst_formalParam}
- The unit: if `T(π_p z) = g(T)` with `g` integral, its nonzero coefficients in degrees `1 + i(q_p − 1)` and its linear coefficient `π_p`, then its coefficient of `z^(q_p)` is a unit. {lean New.CMLattice.isUnit_coeff_primeNorm_of_rescale_formalParam_eq}

## Proof
1. `T` generates `𝒪[[y]]`. {lean lines 190-190}
2. `y` generates `𝒪[[y]]` and `y(π_p z)` lies in it, so `𝒪[[y]]` is stable under `f ↦ f(π_p z)`; as `T` lies in it, so does `T(π_p z)`. {lean lines 191-193}
3. As `T` generates `𝒪[[y]]`, `T(π_p z) = g(T)` for an integral `g`. {lean lines 194-194}
4. The part of `g(T)` in degrees `≡ 1` mod `q_p − 1` is that of `T(π_p z)`, which is `T(π_p z)` since `T` is its own part. So `g(T)` equals (part of `g`)`(T)`, and as `f ↦ f(T)` is injective, `g` is its own part. {lean lines 195-198}
5. Constant terms: `g(0)` is the constant term of `g(T) = T(π_p z)`, which is `T(0) = 0`. {lean lines 199-201}
6. Linear coefficients: that of `g(T)` is `g`'s times `1`, and that of `T(π_p z)` is `π_p` times `1`, so `g` has linear coefficient `π_p`. {lean lines 202-205}
7. A nonzero coefficient of `g` sits in a degree `n ≡ 1` mod `q_p − 1` by step 4, with `n ≥ 1` by step 5, so `n = 1 + i(q_p − 1)` for some `i`. {lean lines 206-213}
8. The unit lemma then makes the coefficient of `z^(q_p)` a unit. {lean lines 214-214}

## About this proof
The source recalls that multiplication by `π_p` on the formal group is an endomorphism in the sense of Lubin and Tate; `g` is that multiplication written in the parameter `T`. The proof finds `g` from two facts: `𝒪[[y]]` is stable under `z ↦ π_p z`, because `π_p` is an integer of `K` and `C` has complex multiplication by it, and `T` generates `𝒪[[y]]`. The shape of `g` follows from the shape of `T`: `T` lives in degrees `≡ 1` mod `q_p − 1`, so `T(π_p z)` does too, and so does `g`, as `f ↦ f(T)` is injective. The unit coefficient is a separate lemma. Its user is the scaled parameter, `exists_scaled_formalParam`, which scales `T` by a root `ϖ` of `ϖ^(q_p − 1) = −π_p/b₁`, `b₁` the coefficient of `z^(q_p)` in `g`.

## Not opened
- The proofs of the unit lemma, of `y(αz) ∈ 𝒪[[y]]` and of the generator properties.
- The definitions of the CM lattice, its translated second coordinate, the `p`-adic place and the Taylor series, beyond the words above.
