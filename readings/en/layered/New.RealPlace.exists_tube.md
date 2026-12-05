## What this proof uses
- Standing assumptions: a Bessel shape with `r` basis indices; `G₁` its unitary group, whose elements are matrices with the operator norm `‖·‖`; `𝖴⁰` the elements of the Bessel unipotent group that fix each frame vector, with the measure `vol` pushed forward from Lebesgue measure on its parameters, a two-sided Haar measure. {lean New.RealPlace.exists_tube} {lean New.Shape.r} {lean New.Shape.G₁} {lean New.Shape.Form.besselU0} {lean New.Shape.besselHaar₀} {lean New.RealPlace.isUnimodularHaar_besselHaar₀}
- Tubes: `C ⊆ G₁` is a tube of size `T` with base `Ω ⊆ 𝖴⁰` when `C` is compact, `Ω` is measurable with `0 < vol(Ω) < ∞`, the elements of `C` have norm at most `T^10`, `C` contains `u y` for `u ∈ Ω` and `‖y‖ ≤ T`, and for each `y ∈ G₁` the `u ∈ 𝖴⁰` with `u y ∈ C` have measure at most `3 vol(Ω)`. {lean New.RealPlace.IsTube}
- Balls: the ball of radius `ρ` in `𝖴⁰` holds the `u` whose Eichler vectors have norm at most `ρ` and whose Eichler scalars have norm at most `ρ²`; it is compact, and of nonzero measure when `ρ > 0`. {lean New.RealPlace.homogeneousBall} {lean New.RealPlace.isCompact_homogeneousBall} {lean New.RealPlace.besselHaar₀_homogeneousBall_ne_zero}
- Norms on a ball: on the ball of radius `ρ`, `‖u‖ ≤ (1 + ρ)²`. {lean New.RealPlace.norm_le_of_mem_homogeneousBall}
- Norm sublevel sets: `{y ∈ G₁ : ‖y‖ ≤ T}` is compact. {lean New.isCompact_U_norm_le}
- Enlarging a ball: for `t > 0`, the ball of radius `r² t + t` has at most `3` times the measure of the ball of radius `r² t`. {lean New.RealPlace.besselHaar₀_homogeneousBall_add_le}
- Products with a ball: if `‖y‖ ≤ T` and `u y` lies in the ball of radius `ρ` times the elements of `G₁` of norm at most `T`, then `u` lies in the ball of radius `ρ + T²`. {lean New.RealPlace.mem_homogeneousBall_of_mul_mem_smul}
- Right translates: for a right invariant measure, a set that is empty or has a right translate inside a second set has measure at most that of the second set. {lean New.measure_le_of_div_mem}

## Proof
1. Put `ρ = r² T²`, let `Ω` be the ball of radius `ρ` and `C` the set of products `u y` with `u ∈ Ω` and `‖y‖ ≤ T`; as `r ≥ 1` and `T ≥ 8 r`, both `T` and `ρ` are at least `1`. {lean lines 898-905}
2. `C` is compact as the product of two compact sets, and `Ω`, being compact, is measurable of finite measure; it has nonzero measure as `ρ > 0`, and `C` contains each `u y` by its definition. {lean lines 906-913}
3. An element `u w` of `C`, with `u ∈ Ω` and `‖w‖ ≤ T`, has norm at most `(1 + ρ)² T`, and `1 + ρ ≤ (8 r)² T² ≤ T⁴` as `8 r ≤ T`; with `T ≤ T²` the norm is at most `T⁸ T² = T^10`. {lean lines 914-920}
4. For `y ∈ G₁`, the slice of `u ∈ 𝖴⁰` with `u y ∈ C` has measure at most `3 vol(Ω)`. {lean lines 921-933}
   1. If the slice holds `u₀`, with `u₀ y = s w`, `s ∈ Ω` and `‖w‖ ≤ T`, put `g = s⁻¹ u₀`, so `g y = w`; for `v` in the slice, `(v g⁻¹) w = v y` lies in `C`, so by products with a ball `v g⁻¹` lies in the ball of radius `ρ + T²`. {lean lines 921-930}
   2. So a right translate of the slice lies in that ball, and by right translates and enlarging a ball with `t = T²`, the slice has measure at most `3 vol(Ω)`. {lean lines 931-933}

## About this proof
This lemma builds the tube on which the kernel bound at the section of a matrix (4.3.233) integrates: a compact set in `G₁`, large enough to contain the translates by a base `Ω` of every element of norm at most `T`, and thin enough that, for each `y`, the `u ∈ 𝖴⁰` with `u y` in it have at most three times the measure of `Ω`. The base is the ball of radius `r² T²`, and the tube is the base times the elements of norm at most `T`. A point of an orbit inside the tube moves the whole slice of that orbit, by one right translation, into the ball of radius `r² T² + T²`, and enlarging the radius by `T²` at most triples the volume, since the base's radius `r² T²` has the form `r² t` of the enlargement fact, with `t = T²`. The bound `T^10` on norms comes from the ball's norms, at most `(1 + r² T²)²`, which is at most `T⁸` once `T ≥ 8 r`. Its user calls it with `T` a fixed power of its own radius.

## Not opened
- The proofs of the facts about balls: their norms, compactness, nonzero measure, enlargement and products.
- The parameters of `𝖴⁰`, its measure and its Haar property, beyond the words above.
