## What this proof uses
- Standing assumptions: a finite place `A` with its involution `c ↦ c̄`, its ring of integers `R` and its additive character `ψ`; the modulus `|c|`, the factor by which multiplication by `c` scales the volume of `A`; a finite index set `Q`; naturals `μ`, `s`. {lean New.Floors.IntegralPlace.exists_kernel_isDisintegration_le}
- The ideal zeta sum: `ζ_R(μ) = Σ [R : I]^(−μ)` over the ideals `I` of `R` of finite index. {lean New.idealZeta}
- Coordinate boxes: for a set `S` of `A`, the points `y` of `A^Q` with every coordinate `y_i` in `S`. {lean New.Floors.coordinateBox}
- Disintegrations: a family `l_ε`, over the skew `ε`, disintegrates the volume along `v ↦ v* J v` if `∫ φ(v* J v, v) dv = ∫∫ φ(δ⁻¹ ε, v) dl_ε(v) dν(ε)` for measurable `φ ≥ 0`, `δ` the skew unit and `ν` the measure on the skew elements, and `∫ φ dl_ε` is finite and continuous in `ε` for continuous `φ ≥ 0` of compact support. {lean New.Floors.Place.IsDisintegration}
- Kernels from images: the images of an s-finite measure under a measurable family of maps form an s-finite (sum of finite) kernel. {lean New.Floors.exists_kernel_eq_map}
- A hyperbolic basis: if `Q` has at least two elements, the standard form on `A^Q` has a basis `B` that begins with a hyperbolic pair and ends with orthonormal vectors, so that its Gram matrix is `(0 1; 1 0)` followed by the identity. {lean New.Floors.IntegralPlace.exists_hyperbolic_basis} {lean New.Floors.planeSumGram}
- Quadric measures: for that Gram matrix and a skew `ε`, the quadric measure is the image of `dt dw dν(a)` under the flat chart, which sends a coordinate `t`, the orthonormal part `w` and a skew `a` to the quadric of norm `δ⁻¹ ε` for that Gram matrix when `t` is a unit. {lean New.Floors.Place.quadricMeasure} {lean New.Floors.Place.flatChart}
- Disintegration from a basis: for such a `B`, the images under `v ↦ B v` of the quadric measures disintegrate the volume of `A^Q` along `v ↦ v* v`. {lean New.Floors.IntegralPlace.isDisintegration_of_hyperbolic_basis}
- Classes modulo a lattice: for a unit `g` and `L = R^Q`, `g L` is the vectors `y` with every `g⁻¹ y_i` in `R`, and the class `y₀ + g L` has volume `|g|^(s + 1)` when `Q` has `s + 1` elements. {lean New.Floors.IntegralPlace.latticeMultiple} {lean New.Floors.IntegralPlace.mem_latticeMultiple} {lean New.Floors.IntegralPlace.residueClass} {lean New.Floors.IntegralPlace.volume_residueClass}
- Unimodular matrices: `J` is unimodular if it is hermitian and lies in `GL(R)`. {lean New.IsUnimodular}
- The mass of a class: if `l_ε` disintegrate the volume along `v ↦ v* J v` for `J` unimodular of rank at least `2μ + 1`, `ψ(c + c̄) = 1` for every `c` and `ζ_R(μ) ≤ 2`, then `l_ε(y₀ + g L) ≤ ζ_R(μ) |g|⁻¹ vol(y₀ + g L)` for every unit `g`. {lean New.Floors.IntegralPlace.measure_residueClass_le_idealZeta}
- The modulus of an inverse: `|u⁻¹| = |u|⁻¹`. {lean New.Floors.Place.modulus_inv}
- The conclusion: if `ψ(c + c̄) = 1` for every `c`, `ζ_R(μ) ≤ 2`, `Q` has `s + 1` elements and `2μ + 1 ≤ s`, then the volume of `A^Q` disintegrates along `v ↦ v* v` into an s-finite kernel `l`, and for each skew `ε` and unit `u`, `l_ε` gives the points `y` with every `u y_i` in `R` mass at most `ζ_R(μ) |u|^(−s)`. {lean New.Floors.IntegralPlace.exists_kernel_isDisintegration_le}

## Proof
1. As `Q` has `s + 1` elements and `2μ + 1 ≤ s`, it has at least two, so the standard form has a hyperbolic basis `B`. {lean lines 150-152}
2. Let `l_ε` be the image of `dt dw dν(a)` under the flat chart for `ε`, followed by `B`; images of one s-finite measure, they form an s-finite kernel `l`. Each `l_ε` is the image under `B` of the quadric measure, so `l` disintegrates the volume along `v ↦ v* v`. {lean lines 153-164}
3. The points `y` with every `u y_i` in `R` are the class `0 + u⁻¹ L`, and the identity matrix is unimodular. {lean lines 165-170}
4. As `|Q| = s + 1 ≥ 2μ + 1`, the mass of a class gives `l_ε` of it at most `ζ_R(μ) |u⁻¹|⁻¹ |u⁻¹|^(s + 1) = ζ_R(μ) |u| |u|^(−s − 1)`, which is `ζ_R(μ) |u|^(−s)` as `|u|` is neither `0` nor infinite. {lean lines 171-179}

## About this proof
This lemma bounds the mass of a box on each quadric `v* v = δ⁻¹ ε` of the standard form at a finite place. The kernel is explicit: a hyperbolic basis turns the standard form into a hyperbolic pair plus an identity, whose quadrics the flat chart parametrises. The box of points with every `u y_i` in `R` is the lattice `u⁻¹ R^Q`, of volume `|u|^(−(s + 1))`, and the general bound on classes allows at most `ζ_R(μ) |u|` times that volume. Its user, the bound at a large lattice datum (4.7.462), takes for `Q` a block of even rank at least `4` and for `μ` half that rank less `2`.

## Not opened
- The proofs of the hyperbolic basis, of the disintegration from it, and of the mass of a class.
- The definitions of the flat chart, the quadric measures, the skew unit and the measure on the skew elements, beyond the words above.
