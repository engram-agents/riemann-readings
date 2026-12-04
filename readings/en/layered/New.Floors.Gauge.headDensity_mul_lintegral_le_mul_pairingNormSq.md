## What this proof uses
- Standing assumptions: a level `F` with group `G` and its Haar measure; a shape with weight `k` and `ϱ` hyperbolic planes, `n = ϱ + 1`; gauges `Γ`, `Γ′` with constants `Λ`, `Λ′`; `j ≤ ϱ`; sequences `p`, `q` of units, `q` a head of length `j` for `Γ`; a cut Bessel function `W`; `S` in the position ball of `Γ′`; `ς ∈ [0, ∞]`; `f : G → [0, ∞]`, not assumed measurable. {lean New.Floors.Gauge.headDensity_mul_lintegral_le_mul_pairingNormSq} {lean New.Floors.Gauge} {lean New.Floors.PlaceData.IsCut} {lean New.Floors.Gauge.positionsOfSize} {lean New.Floors.Size.IsHead}
- Moduli: `|·|` is the modulus of units; `μ_i(u) = |u|^(k + 2(ϱ − i) − 1/2)`, and `μ_i` is `μ_i(u)` for `u` the level unit; the head density is `H = ∏_{i<j} |p_i q_i|^(k/2 + ϱ − i − 1/2)`. {lean New.Floors.PlaceData.floorModulus} {lean New.Floors.PlaceData.headDensity}
- Floor costs: `c ≥ 1` is the constant of Plancherel's formula, `ν` the number of free basis vectors, and `γ_l = μ_l c^ν Λ′^(4900 n)` the cost of floor `l` for `Γ′`. That `c ≥ 1` and `Λ′ ≥ 2`, and that a unit of size `i` has modulus at most `Λ^i`, are fields of a gauge. {lean New.Floors.Gauge.floorConst} {lean New.Floors.PlaceData.FreeIndex}
- Kernels (4.7.255, 4.7.256): with `w` the Weyl ratio of `p`, `q`, `K₁(g, y) = ⟨W g, W y⟩` is a pairing kernel at floor `0`, and `K₂(g, y) = ⟨W g, W(w y)⟩` one at floor `j`. {lean New.Floors.frameCorrelation} {lean New.Floors.weylRatio} {lean New.Floors.PlaceData.IsPairingKernel} {lean New.Floors.Gauge.isPairingKernel_frameCorrelation_one} {lean New.Floors.Gauge.isPairingKernel_frameCorrelation}
- Moments: `Q_i(K, g)` is the integral over the floors below `i` of the weighted squared correlations of `K` from floor `i` on, at `g`. The weighted square product is `P(g) = D Λ^(3·10⁶ n³) Q₀(K₁, g) Q_j(K₂, g)`, with `D = (∏_{i<j} μ_i(p_i⁻¹))²`. {lean New.Floors.PlaceData.weightedSquareIntegral} {lean New.Floors.Gauge.weightedSquareProduct} {lean New.Floors.Gauge.floorsConst}
- The norm: `‖W‖²` is the integral of `|⟨W g, W y⟩|²` over `g` and `y`, each over `U∖G`, `U` the Bessel unipotent group. {lean New.Floors.PlaceData.pairingNormSq} {lean New.Floors.PlaceData.quotientMeasureFrom}
- One frame (4.7.285): for a pairing kernel `K` at floor `i ≤ ϱ`, the integral of `Q_i(K, ·)` over the position ball of `Γ′` is at most `n ∏_{l<ϱ} γ_l` times the integral of `|K|²` over `U∖G` in each variable. {lean New.Floors.Gauge.lintegral_weightedSquareIntegral_le}
- Heads (4.7.286, 4.7.34): with `J = ∏_{i<j} |p_i/q_i|^(k + 2(ϱ − i))`, `H² D J = |q_0 ⋯ q_(j−1)|⁻¹`. A number of size `1` has size `2`, and a unit of size `2` has modulus at most `Λ²`. {lean New.Floors.PlaceData.headDensity_sq_mul_eq_modulus} {lean New.Floors.Size.mem_ofSize_mono}
- Translation (4.7.111): left translation by `w` multiplies the integral over `U∖G` of a measurable `Φ ≥ 0` by `J`. {lean New.Floors.PlaceData.lintegral_weylRatio_mul}
- Cauchy–Schwarz: if `h² ≤ φψ` with `φ`, `ψ` measurable, `(∫ h)² ≤ ∫ φ ∫ ψ`. Gauge constants: `Λ′ ≥ 2`, and `Λ, Λ′ ≥ 1`. {lean New.sq_lintegral_le} {lean New.Floors.Gauge.one_le_loss}

## Proof
1. By the head identity `H² D J = |q_0 ⋯ q_(j−1)|⁻¹`. As `q` is a head, the inverse product has size `1`, hence size `2`, so `H² D J ≤ Λ²`. {lean lines 714-722}
2. `K₁` and `K₂` are pairing kernels at floors `0` and `j`. Let `E₁`, `E₂` be the integrals of `Q₀(K₁, ·)` and `Q_j(K₂, ·)` over the position ball of `Γ′`. {lean lines 723-731}
3. On `S`, `f ≤ u = (ς² P)^(1/2)`, which is measurable, and `S` lies in the position ball. So by Cauchy–Schwarz, as `u² = ς² D Λ^(3·10⁶ n³) Q₀(K₁, ·) Q_j(K₂, ·)`, `(∫_S f)² ≤ ς² D Λ^(3·10⁶ n³) E₁ E₂`. {lean lines 732-751}
4. One frame at floor `0` gives `E₁ ≤ n V ‖W‖²`, with `V = ∏_{l<ϱ} γ_l`. {lean lines 752-754}
5. Translating the inner variable by `w` shows that the squared norm of `K₂` is `J ‖W‖²`, so one frame at floor `j` gives `E₂ ≤ n V J ‖W‖²`. {lean lines 755-763}
6. `n ≤ Λ′^n`, as `Λ′ ≥ 2` and `n < 2^n`. {lean lines 764-766}
7. With `C = c^(νϱ) ∏_{l<ϱ} μ_l`, `V = C Λ′^(4900 n ϱ)`; as `n + 4900 n ϱ ≤ 25000 n²` and `Λ′ ≥ 1`, `Λ′^n V ≤ C Λ′^(25000 n²)`. {lean lines 767-773}
8. Squaring the claim, `H² (∫_S f)² ≤ H² D J ς² Λ^(3·10⁶ n³) (nV)² ‖W‖⁴` by steps 3-5. By steps 1, 6 and 7 this is at most `(Λ ς Λ^(1500000 n³) C Λ′^(25000 n²) ‖W‖²)²`. {lean lines 774-786}

## About this proof
This is the core of the one-shell bound (4.7.313), its user. The gain `ς` of `f` is measured against `P`, a product of the second moments of two correlations, so Cauchy–Schwarz turns the integral of `f` into two integrals, one per correlation. Each is bounded by one frame (4.7.285) on the position ball of `Γ′`. The second correlation is translated by the Weyl ratio `w`, which costs the factor `J`. The head density pays for it, with the help of `D`: `H² D J` is the inverse modulus of the head's product, at most `Λ²`. Two gauges enter: `Γ` for the head and `P`, and `Γ′` for the positions.

## Not opened
- The proofs of one frame (4.7.285), the kernel lemmas (4.7.255, 4.7.256), the head identity (4.7.286), the translation formula (4.7.111) and Cauchy–Schwarz.
- The definitions of the level, the gauges, the position ball, the second moments, the Weyl ratio and the measures on `U∖G`, beyond the words above.
