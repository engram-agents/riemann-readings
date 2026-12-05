## What this proof uses
- Standing assumptions: data `D` for parameters `P`, with the level prime `N`; `m` the number of lifts and `ϱ = ⌊m/2⌋ − 1`; `f` the number of infinite places of `E`; `b` the weight at the `b`-places; `a` the long order; `k = r + 1 − m` the rank of the source; `D_X` the dimension of the space of source forms. {lean New.Data.exists_colengthDvd_upIntegralForms_pow} {lean New.Data.ϱ} {lean New.Data.f} {lean New.Data.b} {lean New.Data.a} {lean New.Data.k} {lean New.Data.SourceForm}
- Size of `m`: `m` is even and at least `10000`, so `ϱ + 1 = m/2`; no step uses this, but it matches the docstring's `Up^(m/2)` with `Up^(ϱ+1)`. {lean New.Data.m_even} {lean New.Data.ten_thousand_le_m}
- Colength (`ColengthDvd`): the colength of `𝒜′` in `𝒜` divides `z` if every finite family in `𝒜` is carried into `𝒜′` by a square matrix over the base ring whose determinant divides `z` there; no inclusion `𝒜′ ⊆ 𝒜` is needed. {lean New.ColengthDvd}
- The ring and the integral forms: `O_ι` is the ring of complex numbers that the embedding `ι` sends to `N`-adic integers; `𝒜_ι` is the `O_ι`-module of source forms integral at the point `1`, that is, with `N`-integral values for the standard lattice. {lean New.embValRing} {lean New.integralFormsAt}
- The up-integral forms: `Up` is the up operator at `Σ_N`; `𝒜′` is the `O_ι`-module of forms `φ` on `X_0` such that `Up^(ϱ+1) φ` is a source form integral at `δ_0`. {lean New.Data.upIntegralForms}
- The summed degree (3.4.233, 3.4.235): `l`, the degree in the last variable of `X_0`, counts its entries in the tableaux of the values, summed over the `D_X` pairs of a class and a basis vector; its mean is at most `f a / k`, so `k l ≤ D_X f a`. {lean New.Data.sumDegreeOf} {lean New.Data.mul_sumDegreeOf_le}
- Colength through powers of `Up` (3.4.240): the preimage under `Up^i` of the forms integral at `δ_0` has colength in `𝒜_ι` dividing `N^(l (i + 1))`. {lean New.Data.colengthDvd_comap_upOperator_pow}
- Comparing sizes (1.3.142): if `|F| ≤ exp s`, `exp s′ ≤ G` and `s < s′`, then `F ≤ G`; the data carry such logarithmic bounds for their sizes. {lean New.Data.le_of_hasLogBound}

## Proof
1. Let `l` be the summed degree in the last variable of `X_0`. {lean lines 277-277}
2. Take `e = l (ϱ + 2)`: `𝒜′` is the preimage under `Up^(ϱ+1)`, so its colength in `𝒜_ι` divides `N^(l (ϱ + 2))` (3.4.240). {lean lines 278-278}
3. The mean degree gives `k l ≤ D_X f a` (3.4.235). {lean lines 279-280}
4. The logarithmic size bounds of the data give `(ϱ + 2) a ≤ m b k` (1.3.142). {lean lines 281-281}
5. As `k > 0`, it suffices to show `k e ≤ k m f b D_X`, read in real numbers as `b` is real. {lean lines 282-283}
6. `k e = k l (ϱ + 2) ≤ D_X f a (ϱ + 2) = D_X f (ϱ + 2) a`, which is at most `D_X f m b k` by step 4. {lean lines 284-288}

## About this proof
This bounds the colength of the up-integral forms `𝒜′`, the forms that `Up`, applied `ϱ + 1` times, makes integral at `δ_0`. By 3.4.240 the preimage under `Up^i` has colength dividing `N^(l (i + 1))`, which for `i = ϱ + 1` is `N^(l (ϱ + 2))`. The rest is arithmetic: the mean degree bounds `l` by `D_X f a / k`, and the size bound of the data trades `(ϱ + 2) a` for `m b k`. Its user, the colength of the composite lift (3.4.256), takes this as the contribution of the level prime `N`.

## Not opened
- The proofs of 3.4.235 and 3.4.240.
- The logarithmic size bounds of the data, and the definitions of the up operator, of integrality at `δ_0` and of the tableaux, beyond the words above.
