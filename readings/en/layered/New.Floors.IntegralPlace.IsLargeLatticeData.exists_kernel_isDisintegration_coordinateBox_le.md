## What this proof uses
- Standing assumptions: a finite place `A` with its involution `c ↦ c̄`, its ring of integers `R` and its additive character `ψ`; the modulus `|c|`, the factor by which multiplication by `c` scales the volume of `A`; a lattice datum `F` at `A` with `ℓ + 1` further hyperbolic pairs, which is large. {lean New.Floors.IntegralPlace.IsLargeLatticeData.exists_kernel_isDisintegration_coordinateBox_le} {lean New.Floors.IntegralPlace.IsLargeLatticeData}
- Large lattice data (4.7.442, 4.7.460): among its conditions, `ψ(c + c̄) = 1` for every `c`, and a bound on the ideal zeta sum that gives `ζ_R(ℓ) ≤ 2`. {lean New.Floors.IntegralPlace.IsLargeLatticeData} {lean New.Floors.IntegralPlace.IsLargeLatticeData.idealZeta_le_two}
- The ideal zeta sum: `ζ_R(μ) = Σ [R : I]^(−μ)` over the ideals `I` of `R` of finite index. {lean New.idealZeta}
- Blocks (4.7.82): a lattice datum with `ℓ + 1` further pairs has blocks of rank `2(ℓ + 1) + 2 = 2ℓ + 4`. {lean New.Floors.PlaceData.blockRank}
- Coordinate boxes: for a set `S` of `A`, the points `y` of `A^Q` with every coordinate `y_i` in `S`. {lean New.Floors.coordinateBox}
- Disintegrations: a family `l_ε`, over the skew `ε`, disintegrates the volume along `v ↦ v* v` if `∫ φ(v* v, v) dv = ∫∫ φ(δ⁻¹ ε, v) dl_ε(v) dν(ε)` for measurable `φ ≥ 0`, `δ` the skew unit and `ν` the measure on the skew elements, and `∫ φ dl_ε` is finite and continuous in `ε` for continuous `φ ≥ 0` of compact support. {lean New.Floors.Place.IsDisintegration}
- The disintegration bound: if `ψ(c + c̄) = 1`, `ζ_R(μ) ≤ 2`, `Q` has `s + 1` elements and `2μ + 1 ≤ s`, then the volume of `A^Q` disintegrates along `v ↦ v* v` into an s-finite (sum of finite) kernel `l`, and for each unit `u` each `l_ε` gives the points `y` with every `u y_i` in `R` mass at most `ζ_R(μ) |u|^(−s)`. {lean New.Floors.IntegralPlace.exists_kernel_isDisintegration_le}
- The conclusion (4.7.462): for `F` large and `p = 2ℓ + 4`, the volume of `A^p` disintegrates along `v ↦ v* v` into an s-finite kernel `l`, and for each skew `ε` and unit `u`, `l_ε` gives the points `y` with every `u y_i` in `R` mass at most `ζ_R(ℓ) |u|^(−(2ℓ + 3))`. {lean New.Floors.IntegralPlace.IsLargeLatticeData.exists_kernel_isDisintegration_coordinateBox_le}

## Proof
1. Apply the disintegration bound with `μ = ℓ`: at the large datum `F`, `ψ` is trivial on the traces `c + c̄` and `ζ_R(ℓ) ≤ 2`. {lean lines 556-556}
2. Take for `Q` the `2ℓ + 4` indices of a block, so that `s = 2ℓ + 3`; then `2ℓ + 1 ≤ 2ℓ + 3`. {lean lines 557-557}

## About this proof
This is the mass bound on the quadrics `v* v = δ⁻¹ ε` of one block, at a large lattice datum: the general bound for the standard form, with its rank and zeta hypotheses read off the datum. The points with every `u y_i` in `R` form the box `u⁻¹ R^p`, whose volume the proof of the bound computes as `|u|^(−(2ℓ + 4))`, with `R` of volume `1`, so the bound is `ζ_R(ℓ) |u|` times the volume of the box. Its users are the gauge of scale `α` (4.7.466), whose block kernel bounds the vectors of size `j` by taking `u = α^j`, and the bound on the box of integral isometries (4.7.472), where each floor contributes at most `ζ_R(ℓ)`.

## Not opened
- The proof of the disintegration bound, including its computation of the box's volume.
- The definitions of lattice data, the skew unit, the volume and the measure on the skew elements, beyond the words above.
