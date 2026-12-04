## What this proof uses
- Standing assumptions: a level `F` with group `G` and its Haar measure; a gauge `Γ` with constant `Λ`; a shape with `ϱ` hyperbolic planes and `n = ϱ + 1`; `j ≤ ϱ`; sequences of units `p`, `q`, with `q` a head of length `j` for `Γ`; a cut Bessel function `W`; `f : G → [0, ∞]` and `c ∈ [0, ∞]`. {lean New.Floors.Gauge.IsShell.setLIntegral_le} {lean New.Floors.PlaceData.IsCut}
- Heads: `q` is a head of length `j` for `Γ` if the inverses of the products `q₀ ⋯ q_(l−1)`, `l ≤ j`, have size `1` for `Γ`. {lean New.Floors.Size.IsHead}
- Notation: `H` is the head density of `p`, `q`; `P(g)` the weighted square product of `p`, `q`, `W` at `g`; `Ω` the shell normalization of `W`, the product of the floor moduli, a power of the Plancherel constant and the squared `L²` norm of the correlation of `W`. {lean New.Floors.PlaceData.headDensity} {lean New.Floors.Gauge.weightedSquareProduct} {lean New.Floors.PlaceData.shellNormalization}
- A shell `S` of height `h` (4.7.310) for `Γ`, `j`, `p`, `q`, `W`: `1 ≤ h < ∞`, a large height forces deep vectors, and `S` is covered by the position balls of a set `𝒢` of at most `2h^(9n)` gauges `Γ′`, each with constant `Λ′ ≤ Λh²`. {lean New.Floors.Gauge.IsShell} {lean New.Floors.Gauge.positionsOfSize}
- The constant of a gauge (4.7.129, 4.7.130): a gauge has `Λ ≥ 2`, so `Λ ≥ 1`. {lean New.Floors.Gauge} {lean New.Floors.Gauge.one_le_loss}
- One frame (4.7.287): let `S′` lie in the position ball of a gauge `Γ′` with constant `Λ′`, and `f(g)² ≤ c² P(g)` on `S′`. Then `H` times the integral of `f` over `S′` is at most `c Ω Λ^(1500000 n³ + 1) Λ′^(25000 n²)`. {lean New.Floors.Gauge.headDensity_mul_lintegral_le_mul_pairingNormSq}

## Proof
1. Take the cover `𝒢` of the shell: at most `2h^(9n)` gauges `Γ′`, with `Λ′ ≤ Λh²`, whose position balls cover `S`. {lean lines 98-100}
2. Let `Q = c Λ^(1500000 n³) Λ^(25000 n²) Λ h^(50000 n²) Ω`. {lean lines 101-102}
3. For each `Γ′` in `𝒢`, one frame bounds `H` times the integral over the part of `S` in its ball by `c Ω Λ^(1500000 n³ + 1) Λ′^(25000 n²)`, and `Λ′ ≤ Λh²` makes this at most `Q`. {lean lines 103-112}
4. The parts of `S` in the balls of the gauges of `𝒢` cover `S`. {lean lines 113-115}
5. As `Λ ≥ 1` and `n ≥ 1`, `Λ^(1500000 n³) Λ^(25000 n²) Λ Λ ≤ Λ^(2·10⁶ n³)`; as `h ≥ 1`, `h^(50000 n²) h^(9n) ≤ h^(10⁵ n²)`. {lean lines 116-123}
6. So `H` times the integral of `f` over `S` is at most the sum over `𝒢` of the integrals over the parts, at most `#𝒢 · Q ≤ 2h^(9n) Q`. As `2 ≤ Λ`, step 5 turns this into the claimed bound. {lean lines 124-135}

## About this proof
The bound for one frame (4.7.287) holds on a set inside one position ball, at a cost of powers of the two constants `Λ` and `Λ′`. A shell is covered by a number of balls polynomial in its height, with constants at most `Λh²`, so summing over the cover costs the factor `2h^(9n)` and turns `Λ′^(25000 n²)` into `Λ^(25000 n²) h^(50000 n²)`. The loose exponents `2·10⁶ n³` and `10⁵ n²` absorb these, using `Λ ≥ 2` for the factor `2`. Its users are 4.7.314, the gain on a remote shell, and 4.7.315, which trades the loss `h^(10⁵ n²)` for a factor `h⁻¹`.

## Not opened
- The proof of 4.7.287.
- The definitions of the level, the gauge, its position balls, the shells, the weighted square product, the head density and the shell normalization, beyond the words above.
