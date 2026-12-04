## What this proof uses
- Standing assumptions: a level `F` with group `G` and its group measure, assumed Haar; a shape with `ϱ` hyperbolic planes; a gauge `Γ`; a kernel `K` on `G × G` and an element `w`; a floor `j ≤ ϱ`. {lean New.Floors.Gauge.lintegral_weightedSquareIntegral_le} {lean New.Floors.Gauge} {lean New.Floors.PlaceData.groupMeasure}
- Pairing kernels: `K` is a pairing kernel at floor `j` for `w` if it obeys the rules of a correlation `K(g, y) = ⟨W g, W(w y)⟩` of a Bessel function `W`, with `w` commuting with the floor group `G^(j)`. {lean New.Floors.PlaceData.IsPairingKernel}
- Weighted squares: with `θ_l` the measure of floor `l`, `K_l(g, y)` is the integral of `K(σ g, σ y)` over the floors from `l` on, and the weighted square of floor `l` at `g` and `h` is `℘_l(g, g h) |K_(l+1)(g, g h)|²`, `℘_l` the weight of length `l`. {lean New.Floors.PlaceData.floorMeasure} {lean New.Floors.PlaceData.partialCorrelation} {lean New.Floors.PlaceData.depthWeight} {lean New.Floors.PlaceData.weightedSquare}
- Second moments: `Q_j(K, h)` is the integral over `θ_(j−1) ∗ ⋯ ∗ θ_0` of the sum, built floor by floor from `j` on, of the integrated weighted squares at `h`. {lean New.Floors.PlaceData.weightedSquareSum} {lean New.Floors.PlaceData.weightedSquareIntegral}
- The position ball, the costs and the norm: the position ball of `Γ` is the set of positions `z` such that `z − 1` divided by the level unit has size `1`; `γ_l` is the cost of floor `l` on it; and `U∖G`, with `U` the Bessel unipotent group, carries the measure `θ_(ϱ+1) ∗ ⋯ ∗ θ_0`. {lean New.Floors.Gauge.positionsOfSize} {lean New.Floors.Gauge.floorConst} {lean New.Floors.PlaceData.quotientMeasureFrom}
- Summing over floors (`lintegral_weightedSquareIntegral_le_of_lintegral_le`): for a measure `μ` in `h`, if for each floor `l` with `j ≤ l ≤ ϱ` the weighted square of floor `l`, integrated in `g` over `θ_l ∗ ⋯ ∗ θ_0` and in `h` over `μ`, is at most `c`, then `∫ Q_j(K, h) dμ(h) ≤ (ϱ + 1) c`. {lean New.Floors.lintegral_weightedSquareIntegral_le_of_lintegral_le}
- One pivot (`lintegral_weightedSquare_le`): for `j ≤ l ≤ ϱ`, the weighted square of floor `l`, integrated in `g` over `θ_l ∗ ⋯ ∗ θ_0` and in `h` over the position ball, is at most `∏_(i<ϱ) γ_i` times the integral of `|K|²` over `U∖G` in each variable. {lean New.Floors.Gauge.lintegral_weightedSquare_le}
- The conclusion: for a pairing kernel `K` at floor `j ≤ ϱ`, the integral of `Q_j(K, ·)` over the position ball of `Γ` is at most `(ϱ + 1) ∏_(l<ϱ) γ_l` times the integral of `|K|²` over `U∖G` in each variable. {lean New.Floors.Gauge.lintegral_weightedSquareIntegral_le}

## Proof
1. Summing over floors, with `μ` the group measure restricted to the position ball and `c` the constant `∏_(i<ϱ) γ_i` times the integral of `|K|²`, reduces the claim to one bound for each floor `l` with `j ≤ l ≤ ϱ`, and that bound is the one-pivot bound at `l`. {lean lines 670-671}

## About this proof
This is the bound for one frame (4.7.285). The second moment `Q_j(K, ·)` collects one weighted square for each floor from `j` to `ϱ`, `ϱ − j + 1` of them, and the lemma on summing over floors states the factor `ϱ + 1`, which does not depend on `j`. Each is bounded by the one-pivot bound with the same constant `∏ γ_l` times the squared norm of `K`. Its user (`New.Floors.Gauge.headDensity_mul_lintegral_le_mul_pairingNormSq`) is the core of the one-shell bound and applies it twice, at floor `0` and at floor `j`.

## Not opened
- The proofs of summing over floors and of the one-pivot bound.
- The definitions of the level, the gauge, the floor measures, the weights, the position ball and the costs, beyond the words above.
