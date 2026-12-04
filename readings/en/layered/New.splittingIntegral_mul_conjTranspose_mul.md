## What this proof uses
- Standing assumptions: a finite index set `n`, signs `ε`, a doubled Harish-Chandra parameter `l = 2λ` for `ε`, a natural `h`, and complex `n × n` matrices `g`, `p`, `r`, `x`. {lean New.splittingIntegral_mul_conjTranspose_mul}
- The hypotheses: `l` has gap `h` (its entries are distinct, congruent to `|n| − 1` modulo `2`, and those at different signs at least `2h` apart); `r g⁻¹ p` is accretive, that is `r g⁻¹ p + (r g⁻¹ p)ᴴ` is positive definite; `x` is invertible and block diagonal for `ε`, that is it commutes with `diag(ε)`. {lean New.HCParam.HasGap} {lean Matrix.IsAccretive} {lean New.blockDiagAlg}
- The splitting integral: `I(p, r) = ∫_K F(k) dk` over `K = U(diag ε) ∩ U(n)` with its Haar measure of mass one, where `F(y) = m_Λ(p y) m_Λ(yᴴ r) / m_{λ+ρ}(yᴴ r g⁻¹ p y)`, `Λ = l.lowestKType` is the highest weight of the lowest `K`-type, `λ + ρ = paramAddRho l` with `ρ` the half sum of the roots positive for `l`, and `m_w` is the product of principal minors of weight `w`. {lean New.HCParam.splittingIntegral} {lean New.HCParam.splittingIntegrand} {lean New.maxCompactU} {lean New.haarK} {lean New.HCParam.lowestKType} {lean New.paramAddRho}
- Products of minors (`weightMinors`): for an integer vector `w`, `m_w(y)` is the product over the integers `t` of the principal minor of `y` on the indices `i` with `t ≤ w_i`, each factor with `t ≤ 0` divided by `det y`; for invertible `y` almost all factors are `1`. {lean New.weightMinors}
- The conclusion: `I(p x, xᴴ r) = I(p, r)`. {lean New.splittingIntegral_mul_conjTranspose_mul}
- Accretive matrices: an accretive matrix is invertible; `yᴴ z y` is accretive for `z` accretive and `y` invertible; and the products of principal minors of an accretive matrix do not vanish. {lean Matrix.IsAccretive.det_ne_zero} {lean Matrix.IsAccretive.conjTranspose_mul_mul} {lean Matrix.IsAccretive.weightMinors_ne_zero}
- Analytic minors: `m_w` is analytic at every invertible matrix. {lean New.analyticAt_weightMinors}
- `F` is a density (`splittingIntegrand_mul_borel`): for `l` of gap `h`, `r g⁻¹ p` accretive and `y` invertible, `F(y b) = |b^{−2ρ_c}|² F(y)` for every invertible block diagonal `b` upper triangular in the order of decreasing `l`, where `b^w = ∏ b_ii^{w_i}` and `2ρ_c` is the sum of the compact roots positive for `l`. {lean New.splittingIntegrand_mul_borel} {lean New.IsBorelMatrix} {lean New.diagChar} {lean New.twoRho}
- Invariance of densities (`integral_haarK_mul_left_of_density`): if `l` has distinct entries and a function `F`, continuous on the invertible block diagonal matrices, has that law for every invertible block diagonal `y` and every such `b`, then `∫_K F(x k) dk = ∫_K F(k) dk` for every invertible block diagonal `x`. {lean New.integral_haarK_mul_left_of_density}

## Proof
1. As `r g⁻¹ p` is accretive, it is invertible, so `r`, `g` and `p` are. {lean lines 303-303}
2. `F` is continuous at each invertible `y`: `p y`, `yᴴ r` and `z = yᴴ (r g⁻¹ p) y` are invertible, `z` being accretive, so by analytic minors the three products of minors are continuous there, and that of `z` is nonzero. {lean lines 304-313}
3. Replacing `(p, r)` by `(p x, xᴴ r)` replaces `F(y)` by `F(x y)`, as `yᴴ xᴴ = (x y)ᴴ`. {lean lines 314-317}
4. So `I(p x, xᴴ r) = ∫_K F(x k) dk`. As `F` is a density and the entries of `l` are distinct, invariance of densities makes this `∫_K F(k) dk = I(p, r)`. {lean lines 318-320}

## About this proof
This is the invariance of the splitting integral when an invertible block diagonal `x` is moved from `p` to `r`, as `p x` and `xᴴ r`. Inside the integral the change is the translation `k ↦ x k` by an element of the complexified group, which is in general not unitary, so the invariance of the Haar measure of `K` alone does not give it. It holds because `F` changes by `|b^{−2ρ_c}|²` under the upper triangular block diagonal `b`, which makes `F` a density. Its users are `fderiv_splittingIntegral_eq_zero`, which shows that the derivative of `I` vanishes along block diagonal directions, and `flenstedJensen_eq_integral_of_eq_mul_mul_conjTranspose`, which writes Flensted-Jensen's integral through a splitting `g = p z qᴴ`.

## Not opened
- The proofs of the density law of `F` and of the invariance of densities (block by block, by Fubini's theorem).
- The proofs on accretive matrices and analytic minors.
- The definitions of the lowest `K`-type, of `ρ` and of the Haar measure of `K`, beyond the words above.
