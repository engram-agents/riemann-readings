## What this proof uses
- Standing assumptions: a shape `𝔰` with `ϱ` hyperbolic pairs, frame vector `z` and definite summand `X₀`, with basis `x_i`, `i ∈ κ`, and rank `|X₀|`; `J₁` is the Gram matrix of the form (the pairs, the identity on `X₀`, `z` of norm `−1`), of size `r`; `G₁ = U(J₁)`, with Haar measure normalised through its compact dual; `n` is a finite type. {lean New.LeGramFibre.mconv_embedH_le} {lean New.Shape.G₁} {lean New.Shape.J₁} {lean New.Shape.BesselIndex} {lean New.Shape.k} {lean New.Shape.r}
- Fibre measures: `l` is at most the fibre measure `dω / dλ` of a map `π` over `b` if, for every lower semicontinuous `K ≥ 0`, a bound `∫_{π ∈ S} K dω ≤ C λ(S)` for all open `S` inside some fixed neighbourhood of `b` gives `∫ K dl ≤ C`. {lean New.LeFibreMeasure}
- Gram fibre: for a hermitian involution `J`, a measure on `U(J)` is below the fibre measure at a tuple `ℰ` when its image under `g ↦ g ℰ` is at most the fibre measure, for Lebesgue measures, of the Gram map over the Gram matrix of `ℰ`. {lean New.LeGramFibre} {lean New.gramCoords} {lean New.inclMatrix}
- The definite summand: `Ξ` is the matrix with columns `x_i`; `Ξᴴ Ξ = 1` and `J₁ Ξ = Ξ`; `embedH h` acts as `h` on the span of the `x_i` and as the identity on its orthogonal complement; `μ_H` is the Haar probability measure of `H = U(X₀)` carried into `G₁` by `embedH`. {lean New.Shape.definiteCols} {lean New.RealPlace.conjTranspose_definiteCols_mul_self} {lean New.RealPlace.J₁_mul_definiteCols} {lean New.RealPlace.embedH} {lean New.RealPlace.coe_embedH}
- Basis columns: columns chosen by an injective map are orthonormal; two families with no common index are orthogonal; `joinCols e` puts two families of columns in the places given by `e`. {lean New.RealPlace.inclMatrix_gram_eq_one} {lean New.RealPlace.inclMatrix_gram_eq_zero} {lean New.joinCols}
- Products with a tuple: for a hermitian involution `J`, if `ℰᴴ ℰ = 1`, `𝒬ᴴ 𝒬 = 1`, `ℰᴴ J 𝒬 = 0` and the column counts add up to the size, the image of Lebesgue measure under `y ↦ J ℰ 𝒜 + 𝒬 y` is at most the fibre measure of `y ↦ ℰᴴ J y` over `𝒜`. {lean New.leFibreMeasure_conjTranspose_mul_mul}
- The definite case: the image under `h ↦ h Ξ` of `volU(|X₀|)/2^|X₀|` times `μ_H` is at most the fibre measure of the Gram map over the Gram matrix of `Ξ`, for the image of Lebesgue measure under `y ↦ Ξ y`; `volU(j)` is the volume of `U(j)`, and it is positive. {lean New.RealPlace.leFibreMeasure_definiteCols} {lean New.volU} {lean New.volU_pos}
- Two steps: if `l` is at most the fibre measure `dω / dλ` of `π` over `b`, and `l′` at most the fibre measure `dl / dλ′` of a continuous `π₂` over `b′`, then `l′` is at most the fibre measure `dω / d(λ × λ′)` of `(π, π₂)` over `(b, b′)`. {lean New.LeFibreMeasure.trans}
- Appending: let `𝒯 = joinCols e (ℰ₁, ℰ₂)`. If `m` is below the fibre measure at `ℰ₁`, `m′` almost surely fixes `ℰ₁`, and the image of `m′` under `g ↦ g ℰ₂` is at most the fibre measure of `y ↦ (ℰ₁ᴴ J y, Gram of y)` over its value at `ℰ₂`, then `m ∗ m′` is below the fibre measure at `𝒯`. {lean New.LeGramFibre.append}
- Fixing almost surely: the image of a measure under a measurable map into `G₁` whose values all fix a tuple almost surely fixes it. {lean New.RealPlace.ae_map_mul_eq}
- The Haar bound: a measure below the fibre measure at the identity basis of `U(J)`, of size `r`, is at most `volU(r)/2^r` times Haar measure. {lean New.LeGramFibre.le_haar}

## Proof
1. Complete `g ℰ` to a basis by the `x_i`, which is the definite case; let `ϰ = volU(|X₀|)/2^|X₀|`, which is positive. {lean lines 113-117}
2. `ℰ` is orthonormal and orthogonal to the `x_i`, so `ℰᴴ J₁ Ξ = 0`, as `J₁` fixes `Ξ`. {lean lines 118-121}
3. So the image of Lebesgue measure under `y ↦ Ξ y` is at most the fibre measure of `y ↦ ℰᴴ J₁ y` over `0`. {lean lines 122-125}
4. `ℰ` and the `x_i`, joined by `e`, form the identity basis, and `embedH u` fixes `ℰ`. {lean lines 126-130}
5. With the definite case, in two steps, the image of `ϰ μ_H` under `g ↦ g Ξ` is at most the fibre measure of `y ↦ (ℰᴴ J₁ y, Gram of y)` over its value at `Ξ`; as `ϰ μ_H` almost surely fixes `ℰ`, appending, `m ∗ ϰ μ_H` is below the fibre measure at the identity basis. {lean lines 131-138}
6. As `r = 2ϱ + 1 + |X₀|`, the constant is `ϰ⁻¹ volU(r)/2^r`, and the Haar bound for `m ∗ ϰ μ_H`, divided by `ϰ`, gives the claim. {lean lines 139-151}

## About this proof
This is the last stage of choosing a basis vector by vector: once the `2ϱ + 1` vectors outside `X₀` are placed, the rest of the basis is a basis of the definite complement, which `H = U(X₀)` moves with its Haar measure. The definite case and the orthogonality of `ℰ` to `X₀` make that last block a fibre measure over the first, so appending it gives a fibre measure at the whole basis, and the Haar bound turns that into a multiple of Haar measure. Its users are the bound on the inverse group measure, 4.7.334, and the bound for the fibre measure on frames, `mconv_fixerHaar_le`, in the same file.

## Not opened
- The proofs of the definite case, of appending, of the Haar bound and of the products with a tuple.
- The definitions of the Gram map's coordinates, of `joinCols` and of convolution of measures, beyond the words above.
