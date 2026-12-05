## What this proof uses
- Standing assumptions: a CM field `E` with a CM type and Weil data; hermitian spaces `S`, `T` over `E` of ranks `|S|`, `|T|` with `2|S| < |T|`, each with its signs, the diagonal form at the infinite places; continuous circle-valued characters `χ₁`, `χ₂` of the norm-one ideles trivial on `E`; `G` the adelic points of `U(S)` and `Γ` its rational points. {lean New.SiegelWeil.inner_product_formula} {lean New.AutChar}
- Data and the Weil action: data `φ`, `φ′` are Schwartz–Bruhat functions on `Hom(S, T)`; `ω` is the Weil representation of `U(S) × U(T)` twisted by `χ₁`, `χ₂`, and `⟨φ′, ω(g) φ⟩` its matrix coefficient at `(g, 1)` for the twist by `1`, `χ₂`. {lean New.pairWeil} {lean New.SiegelWeil.weilMatrixCoeff}
- Clean data: `φ` is clean if all signs of `S` agree, or if `φ` is a product `Φ ⊗ f` with `Φ` Schwartz–Bruhat above a set of places disjoint from its conjugate, such that at some place every matrix where `Φ` is nonzero has a left inverse; then only graphs of isometries contribute to Siegel–Weil. {lean New.SiegelWeil.IsClean}
- Functions: `y` is automorphic of rapid decay if it is automorphic and `|y(g)| ht(g)^l` is bounded for every `l`, `ht` the height; `R` is right translation; `⟨y′, y⟩` is the Petersson product, the integral of `conj(y′) y` over `[U(S)] = Γ∖G`. {lean New.Space.rapidFunctions} {lean New.Space.petersson} {lean New.Space.quotMeasure}
- Lifts: the theta lift of `y` by `φ` is `h ↦ ∫_{[U(S)]} θ(ω(g, h) φ) y(g) dg`, a function on `U(T)`, with `θ` the theta functional; the kernel is that of the Weil action of the pair. {lean New.Space.lift} {lean New.pairThetaKer}
- The doubling identity (`integral_conj_theta_mul_theta`): for `2|S| < |T|` and `φ` clean, the integral over `[U(T)]` of the conjugate theta kernel of `φ′` at `g′` times that of `φ` at `g` is `vol([U(T)])` times the sum over `γ ∈ Γ` of `⟨φ′, ω(g′⁻¹ γ g) φ⟩`. {lean New.SiegelWeil.integral_conj_theta_mul_theta}
- The doubling bound (`exists_doubling_le_height`): for `2|S| < |T|`, both sides of the doubling identity with absolute values inside are at most a finite constant `C` times `(ht(g) ht(g′))^l` for some `l`. {lean New.SiegelWeil.exists_doubling_le_height}
- Unfolding: `((g′, g), γ) ↦ (g′, g′⁻¹ γ g)` carries the measure of `[U(S)] × [U(S)] × Γ`, counting on `Γ`, to that of `[U(S)] × G`. {lean New.SiegelWeil.measurePreserving_quotMeasure_unfold}
- Products of bounds: if `|y| ht^l ≤ B` and `|y′| ht^l ≤ B′`, then `C (ht(g′) ht(g))^l |y′(g′)| |y(g)| ≤ C B′ B`. {lean New.SiegelWeil.enorm_mul_height_pow_le}
- The conclusion: for `φ` clean, `φ′` any datum (by default `φ`), and `y`, `y′` automorphic of rapid decay, `I(g) = ⟨φ′, ω(g) φ⟩ ⟨y′, R(g) y⟩` is integrable on `G`, and the Petersson product of the lifts of `y′` by `φ′` and of `y` by `φ` is `vol([U(T)]) ∫_G I(g) dg`. {lean New.SiegelWeil.inner_product_formula}

## Proof
1. Let `Ψ(g′, g) = ⟨φ′, ω(g) φ⟩ conj(y′(g′)) y(g′ g)`; `y` and `y′` are continuous, as automorphic functions. {lean lines 535-543}
2. The doubling bound gives `C` and `l`, and rapid decay gives `B` and `B′` for that `l`; the constant `C B′ B` has finite integral over `[U(S)] × [U(S)]`. {lean lines 544-549}
3. By unfolding and the doubling bound on the sum over `Γ`, `Ψ` is integrable on `[U(S)] × G`. {lean lines 550-563}
4. By the doubling bound on the integral over `[U(T)]`, `conj(y′(g′)) y(g)` times the product of theta kernels is integrable on `[U(S)]² × [U(T)]`. {lean lines 564-573}
5. `I(g)` is the integral of `Ψ(g′, g)` over `g′ ∈ [U(S)]`, so `I` is integrable by step 3. {lean lines 574-578}
6. The Petersson product of the lifts is the integral over `[U(T)]` of the integral over `[U(S)]²` of that product. {lean lines 579-584}
7. Swapping the integrals by step 4, the doubling identity turns it into `vol([U(T)])` times the integral over `[U(S)]²` of the sum over `γ` of `Ψ(g′, g′⁻¹ γ g)`. {lean lines 585-590}
8. Unfolding turns that into `vol([U(T)])` times the integral of `Ψ` over `[U(S)] × G`, which is `vol([U(T)]) ∫ I`. {lean lines 591-593}

## About this proof
This is Rallis' inner product formula by doubling, before the choice of a sharp datum: the Petersson product of two theta lifts is the volume of `[U(T)]` times the integral over `U(S)(𝔸)` of a matrix coefficient of the Weil representation times a matrix coefficient of right translation. The proof integrates the doubling identity against `conj(y′(g′)) y(g)` and unfolds the sum over the rational points of `U(S)` against one of the two integrals. The doubling bound and the rapid decay of `y`, `y′` give the integrability that both swaps need. Its user (`IsSharp.petersson_lift_eq_integral`) applies it to `φ = v ⊗ F` with `F` sharp, and then computes the finite part of the integral.

## Not opened
- The proofs of the doubling identity, the doubling bound and unfolding.
- The definitions of the Weil representation, theta kernels and lifts, clean data, heights and the measures, beyond the words above.
