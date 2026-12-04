## What this proof uses
- Standing assumptions: a shape `𝔰` with `ϱ` hyperbolic planes, frame vector `z` and definite summand `X₀`; `G₁` is the unitary group of the whole space, of rank `r`, with Haar measure `dg` normalised through the compact dual; `|X₀|` is the rank of `X₀`; and the sizes `RealPlaceSizes` hold for a box radius `ρ`, an exponent `s` and a base `b`. {lean New.Floors.RealPlaceSizes.inv_groupMeasure_le} {lean New.Floors.RealPlaceSizes} {lean New.Shape.G₁} {lean New.Shape.J₁} {lean New.Shape.r} {lean New.Shape.k}
- The floors: floors `0, …, ϱ − 1` hold the hyperbolic pairs, floor `ϱ` (the top) holds only `z`, and floor `ϱ + 1` is `X₀`. {lean New.Floors.FloorGroups.floorOf} {lean New.Shape.top} {lean New.Shape.besselFrame} {lean New.Shape.indexX₀} {lean New.Shape.n}
- The measures of the place datum at `ℂ`: `θ_l` is the measure of floor `l`; `𝖯 = partialGroupMeasure 0 ϱ` is `(η_(ϱ−1) ∗ θ_(ϱ−1)) ∗ ⋯ ∗ (η_0 ∗ θ_0)`, with `η_l` the Heisenberg measure of floor `l`; `𝖬 = groupMeasure` runs in the same way over floors `0, …, ϱ + 1`. For a measure `μ`, `μ⁻¹` is its image under `g ↦ g⁻¹`. {lean New.Floors.RealPlaceSizes.complexData} {lean New.Floors.PlaceData.groupMeasure} {lean New.Floors.PlaceData.floorMeasure} {lean New.Floors.PlaceData.partialGroupMeasure}
- The last floors: `η_l` is the unit mass at `1` for `l ≥ ϱ`, and `θ_(ϱ+1)` is `μ_H`, the Haar probability measure of `U(X₀)` carried into `G₁`, which is invariant under inversion. {lean New.Floors.heisenbergMeasure_eq_dirac_one} {lean New.RealPlace.embedH} {lean New.Floors.instIsInvInvariantSubtypeGeneralLinearGroupBesselIndexComplexMemSubgroupGMiddleGramOfNatMapκUMatrixEmbedHVolume}
- Splitting and inverting: a descending convolution gains its next term on the left, and `(μ ∗ ν)⁻¹ = ν⁻¹ ∗ μ⁻¹`. {lean New.Floors.descConv_succ} {lean New.Floors.inv_mconv}
- Fibre bound: a measure `m` on `G₁` is below the fibre measure at a tuple `ℰ` of basis vectors when the image of `m` under `g ↦ g ℰ` is at most the fibre measure of the Gram map over the Gram matrix of `ℰ`. {lean New.LeGramFibre} {lean New.inclMatrix}
- The first floors (4.7.333): for `l ≤ ϱ`, `2^(−2l)` times the inverse of `partialGroupMeasure 0 l` is below the fibre measure at the basis vectors of the floors below `l`. {lean New.Floors.RealPlaceSizes.leGramFibre_partialGroupMeasure}
- One more floor (4.7.331): for a floor `l ≤ ϱ`, if `m` is below the fibre measure at the basis vectors of the floors below `l`, then `m ∗ θ_l⁻¹/2` is below it at those vectors and the frame vector of floor `l`. {lean New.Floors.RealPlaceSizes.leGramFibre_mconv_floorMeasure}
- Volumes: `volU(j)` is the volume of the unitary group `U(j)`. {lean New.volU}
- Definite complement: if `m` is below the fibre measure at the `2ϱ + 1` basis vectors outside `X₀`, then `m ∗ μ_H ≤ volU(r)/(volU(|X₀|) 2^(2ϱ+1))` times `dg`. {lean New.LeGramFibre.mconv_embedH_le}

## Proof
1. Add `z` to the hyperbolic pairs. These `2ϱ + 1` vectors and the basis of `X₀` enumerate the basis once each, and the complement `X₀` of the first part is definite. {lean lines 461-469}
2. A basis vector lies on a floor below `ϱ + 1` exactly when it lies on a floor below the top or is `z`. {lean lines 470-472}
3. Put `m = (2^(−2ϱ) 𝖯⁻¹) ∗ (θ_ϱ⁻¹/2)`. The first floors with `l = ϱ` and one more floor with `l = ϱ` show that `m` is below the fibre measure at the `2ϱ + 1` vectors of step 1. {lean lines 473-477}
4. Splitting off the last two floors, whose `η_l` are unit masses, and inverting gives `𝖬⁻¹ = 𝖯⁻¹ ∗ θ_ϱ⁻¹ ∗ μ_H`, as `μ_H⁻¹ = μ_H`. {lean lines 478-480}
5. Pulling out the factors `1/2`, this is `2^(2ϱ+1) (m ∗ μ_H)`. {lean lines 481-483}
6. By the definite complement, `m ∗ μ_H ≤ volU(r)/(volU(|X₀|) 2^(2ϱ+1))` times `dg`. {lean lines 484-487}
7. The powers of `2` cancel, so `𝖬⁻¹ ≤ (volU(r)/volU(|X₀|))` times `dg`. {lean lines 488-490}

## About this proof
The inverse of `𝖬` moves the basis vectors one floor at a time. Along the hyperbolic pairs and then `z`, 4.7.333 and 4.7.331 keep the image of the tuple moved so far below the fibre measure of the Gram map, at the cost of a factor `1/2` per vector. What is left is the definite space `X₀`, where the floor measure is the Haar measure of `U(X₀)`, and the comparison with the Haar measure of `G₁` gives back the same powers of `2`. Its user is 4.7.336, `haarRatio_le`, which turns this into the bound `c ≤ volU(r)/volU(|X₀|)` on the constant of 4.7.338.

## Not opened
- The proofs of the first floors (4.7.333), one more floor (4.7.331) and the definite complement.
- The definitions of the sizes, the place datum at `ℂ`, its Heisenberg and floor measures, and the fibre measure of the Gram map, beyond the words above.
