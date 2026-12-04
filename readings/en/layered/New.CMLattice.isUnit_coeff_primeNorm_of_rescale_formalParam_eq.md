## What this proof uses
- Standing assumptions: a prime `d ≡ 7 mod 8`, `K = ℚ(√−d)` and a CM lattice `C` for `K`; a prime `p` with a fixed `p`-adic place `ι_p : ℂ → ℂ_p`; `𝒪` the valuation ring of `ℂ_p`, and "integral" means with coefficients in `𝒪`; `g` an integral series. {lean New.CMLattice.isUnit_coeff_primeNorm_of_rescale_formalParam_eq} {lean New.valRingCp} {lean New.seriesToCp}
- The numbers of `p`: `q_p` is `p²` if `(p/d) = −1` and `p` otherwise, so `q_p > 1`; `π_p` is `√−d` if `p = d` and `p` otherwise, an integer of `K`, and read in `𝒪` through `ι_p` it is not a unit. {lean New.primeNorm} {lean New.one_lt_primeNorm} {lean New.piPrime} {lean New.piPrime_mem_quadInt} {lean New.piPrimeInt} {lean New.not_isUnit_piPrimeInt}
- The series ring: `y` is the `p`-adic Taylor series of the translated `y` of `C`, and `𝒪[[y]]` is the ring of the series `h(y)` with `h` integral. {lean New.CMLattice.integralSeriesRing}
- The formal parameter: `T` is the part of `y` in degrees `≡ 1` mod `q_p − 1`; `T = z + ⋯`, and `T` generates `𝒪[[y]]`, so it lies in `𝒪[[y]]`. {lean New.CMLattice.formalParam} {lean New.CMLattice.constantCoeff_formalParam} {lean New.CMLattice.coeff_one_formalParam} {lean New.CMLattice.isSeriesGenerator_formalParam} {lean New.IsSeriesGenerator.generator_mem}
- Reduced order: for `F ∈ 𝒪[[y]]`, write `F = h(y)` with `h` integral; the reduced order of `F` is the order of `h` modulo the maximal ideal of `𝒪`, possibly `∞`. {lean New.CMLattice.reducedOrder}
- Order one: an `F ∈ 𝒪[[y]]` with constant term `0` whose coefficient of `z` has absolute value `1` has reduced order `1`. {lean New.CMLattice.reducedOrder_eq_one}
- Substitution: for `F ∈ 𝒪[[y]]` with constant term `0` and `h` integral, the reduced order of `h(F)` is the order of `h` modulo the maximal ideal times the reduced order of `F`. {lean New.CMLattice.reducedOrder_subst}
- Inseparable degree: `o(α)` is the reduced order of `y(α z)`; for `α` an integer of `K` and `F ∈ 𝒪[[y]]`, the reduced order of `F(α z)` is that of `F` times `o(α)`. {lean New.CMLattice.insepDegree} {lean New.CMLattice.reducedOrder_rescale}
- Inseparable degree of `π_p`: `o(π_p) ≤ q_p`, a case of Deuring's criterion. {lean New.CMLattice.insepDegree_piPrime_le}

## Proof
1. Suppose the coefficient of `z^(q_p)` in `g` is not a unit. Note `q_p > 1` and `T ∈ 𝒪[[y]]`. {lean lines 152-156}
2. `T` has constant term `0` and coefficient `1` at `z`, so by order one it has reduced order `1`. {lean lines 157-158}
3. By substitution, `T(π_p z) = g(T)` has reduced order the order of `g` modulo the maximal ideal times the reduced order `1` of `T`; by the inseparable degree, as `π_p` is an integer of `K`, it is `o(π_p)` times that `1`. {lean lines 159-162}
4. A nonzero coefficient of `g` in degree at most `q_p` sits in degree `1 + i(q_p − 1)`: for `i = 0` it is `π_p`, for `i = 1` the assumed non-unit, and `i ≥ 2` is beyond `q_p` as `q_p > 1`. So the order of `g` modulo the maximal ideal is at least `q_p + 1`. {lean lines 163-174}
5. With step 3 and `o(π_p) ≤ q_p`, this gives `q_p + 1 ≤ q_p`, a contradiction. {lean lines 175-177}

## About this proof
In the module's account of Lubin–Tate's formal complex multiplication, this is where the bound on the height of the formal group enters. The proof counts orders modulo the maximal ideal of `𝒪`. As `T = z + ⋯`, the order of `g` there equals that of `y(π_p z)`, the inseparable degree `o(π_p)`, which Deuring's criterion bounds by `q_p`. The degree condition leaves only `z` and `z^(q_p)` in degrees up to `q_p`, and the coefficient of `z` is `π_p`, a non-unit; so if the coefficient of `z^(q_p)` were a non-unit too, the order would exceed `q_p`. For example, for `p = d = 7`: `q_p = 7`, `π_p = √−7`, `g` lives in degrees `1, 7, 13, …`, and its coefficient of `z⁷` is a unit. Its user, multiplication by `π_p` (`exists_rescale_piPrime_formalParam_eq`), writes `T(π_p z) = g(T)` and applies this lemma to that `g`.

## Not opened
- The proofs of order one, substitution, the inseparable degree and the inseparable degree of `π_p`.
- The definitions of the CM lattice, its translated `y`, the `p`-adic place and the Taylor series, beyond the words above.
