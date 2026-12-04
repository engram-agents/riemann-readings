## What this proof uses
- Standing assumptions: the hermitian space `V` over the CM field `E`, with signs `ε` and grading `Y`, fits the filling data `S` (type `l`, weight `kw`, central element `η`); `E` has Weil data; `ȷ · Y.genericConst = −(M ϖ)⁻¹`, with `ȷ = WeilData.j`, `M = S.M`, `ϖ = S.deltaE`. `R = U ⋊ H` is `Y`'s Bessel group. {lean New.Filling.Fits.exists_dotProduct_besselFn_eq_integral} {lean New.Filling.Fits} {lean New.Grading.besselGroup}
- Real points: `U` is the unipotent part of `R` and `H` the unitary group of the standard definite space of the shape. `R(F_∞)` is the group of real points of `R`, with Haar measure `ds`; `G(F_∞)` is the product over the infinite places of the unitary groups of the signs `ε`. {lean New.Grading.besselReal}
- Classes: for a class `c` and `s ∈ R(F_∞)`, the class section is `(s, h_c) ∈ R(𝔸)`, with `h_c` the finite point of `c`; `c.out` is the chosen representative of `c`. {lean New.Filling.Classes} {lean New.Filling.Fits.classSection}
- The character `ψ_U` of `R(𝔸)` (4.4.814, 4.4.816): `besselChar`, the extension of `ψ_U` from `U` that the `ȷ` condition allows; it is multiplicative and trivial on the image of `H(𝔸)`; only its value `1` at the identity is used. For real `s`, `ψ_U(s)` means its value at `(s, 1)`. {lean New.Filling.Fits.besselChar} {lean New.Filling.Fits.besselChar_mul} {lean New.Filling.Fits.besselChar_inclX}
- The Bessel function as one integral (4.4.758): there are `g₀ ∈ G(F_∞)` and a linear form `λ` with, for every `y ∈ G(F_∞)` and every `ζ` in the Weyl module, the coordinates of `ζ`, paired with the full Bessel function at the image of `y` equal to `∫_{R(F_∞)} conj 𝒦(g₀⁻¹ s y) ψ_U(s)⁻¹ λ(m_s ζ) ds`, where `𝒦 = typeKernel l ε` and `m_s` is the real Levi part of `s`, acting on the Weyl module. {lean New.Filling.Fits.exists_besselFn_eq_integral} {lean New.typeKernel}
- The source function at a class section (4.4.829): under the `ȷ` condition, for an algebraic form `ψ`, a linear form `λ` and `𝒲 = sourceFn λ (η ψ)`, `𝒲(s, h_c) = ψ_U(s) λ(m_s⁻¹ ψ(c.out))`. {lean New.Filling.Fits.sourceFn_classSection}
- Unimodular: the Haar measure of `R(F_∞)` is also right invariant. {lean New.Grading.isMulRightInvariant_haar_besselReal_besselFin}

## Proof
1. The Bessel function as one integral gives `g₀` and `λ`; these are the theorem's. `R(F_∞)` is unimodular. {lean lines 288-292}
2. For `ψ`, `c` and `y`, put `ζ = ψ(c.out)` into the integral and replace `s` by `s⁻¹`, which keeps the Haar measure of a unimodular group. The integrand becomes `conj 𝒦(g₀⁻¹ s⁻¹ y) ψ_U(s⁻¹)⁻¹ λ(m_{s⁻¹} ζ)`. {lean lines 293-293}
3. It remains to compare the integrands at each `s`. As `(s⁻¹, 1) = (s, 1)⁻¹` in `R(𝔸)`, and `ψ_U` is multiplicative and `1` at the identity, `ψ_U(s⁻¹)⁻¹ = ψ_U(s)`. {lean lines 294-299}
4. The Levi part of `s⁻¹` is `m_s⁻¹`, so by the source function at a class section the integrand is `conj 𝒦(g₀⁻¹ s⁻¹ y) 𝒲(s, h_c)`. {lean lines 300-301}

## About this proof
The theorem rewrites the Bessel integral formula (4.4.758) in the form its user needs. That formula integrates `conj 𝒦(g₀⁻¹ s y)` against `ψ_U(s)⁻¹` and the action of the Levi part of `s`. Replacing `s` by `s⁻¹`, allowed because `R(F_∞)` is unimodular, turns these into `ψ_U(s)` and the inverse Levi action, which together are the source function `𝒲` at the class section `(s, h_c)` (4.4.829). Its user is 4.4.842, which needs the Bessel coordinates of `ψ(c.out)` as one integral of `𝒲` over `R(F_∞)`.

## Not opened
- The proofs of the Bessel function as one integral (4.4.758), of the source function at a class section (4.4.829), of the properties of `ψ_U` and of unimodularity.
- The definitions of the Bessel group, the classes and their points, the character `ψ_U`, `sourceFn` and the type kernel, beyond the words above.
