## What this proof uses
- Standing assumptions: admissible data `D` over the CM field `E`, with `m` lifts and principal level `M = p₀ p₁`; a lift `j`, a choice `i` of rows, a matrix `Y` over `E` on the indices of `W♭ = E^(6m+1)`, a ring map `φ : ℂ → ℂ`, and values `z` for the variables in the columns of `W^add` at each infinite place. {lean New.Data.hasWeightNormSqLeIf_stackedDetProd} {lean New.Data.M}
- Numbers of the data: `r` its rank, `k = r + 1 − m` the rank of the source, `t = 5r`, and `Δ = 2r⁸` the gap between the weights of consecutive lifts. {lean New.Data.k} {lean New.Data.t} {lean New.Data.halfGap} {lean New.Data.gap}
- Determinants (`DetIndex`, `constantRows`): at an infinite place `τ` there is one determinant for each column of the diagram `μ⁺`: `colsPlus τ h` of height `h` for each `h < r₊ = k + j − 1`, and `Δ′ = Δ/2 − (t + 1)/2` of height `r₊`. Each stacks `2m` constant rows `𝖼` over rows of variables. {lean New.Data.DetIndex} {lean New.Data.constantRows} {lean New.Data.reducedHalfGap} {lean New.Data.posRank}
- The product (`stackedDetProd`, `inFirstCols`): `P_V` is the product over places `τ` and columns `l` of `det(𝖼_(τ,l); X z)`, read as a polynomial in the first `r₊` columns `X` with coefficients polynomials in the other columns `z`. {lean New.Rows.stackedDetProd} {lean New.Rows.inFirstCols}
- Weight and size (`HasWeightNormSqLeIf`): a polynomial has weight `ω` and, under a condition `p`, squared norm at most `B`, if it is the polynomial of a coordinate vector `ξ` of weight `ω`, column counts at each place and height, with `‖ξ‖² ≤ B` when `p` holds. {lean New.HasWeightNormSqLeIf}
- Small specialisations (`IsSmallSpecialization`): `φ` of every conjugate of an entry of `Y` and of every value of `z` has norm at most `M⁴`. {lean New.Data.IsSmallSpecialization}
- One determinant (`hasWeightNormSqLeIf_stackedDet`): for a column of height `h` at `τ`, the specialised determinant has weight one column of height `h` at `τ` and, for small specialisations, squared norm at most `(M⁹)^(12m + 1)`. {lean New.Data.hasWeightNormSqLeIf_stackedDet}
- Products (`HasWeightNormSqLeIf.prod`): if each factor `F_u` has weight `ω_u` and, under `p`, squared norm at most `B_u`, the product has weight `Σ ω_u` and, under `p`, squared norm at most `Π B_u`. {lean New.HasWeightNormSqLeIf.prod}
- Column counts (`targetParameter_eq`): the target parameter, from which the column counts of the descent pair are read, has entry `k/2 − 1 − s` for `s < k − 1` and `Δ/2 − κ − (s + 5/2 − k)Δ` beyond, `κ` the weight at the place. {lean New.Data.targetParameter_eq}
- The columns of `μ⁺` (`descentPair`): `colsPlus τ h` is `ς(h − 1)` less the larger of `ς(h)` and `⌊t/2⌋ − w_j(τ)`, minus 1 and not below 0, with `ς` the target parameter at `τ` and `w_j(τ)` the weight of the lift. So `colsPlus τ` is `Δ′` at the height `r₊` and `0` above it. {lean New.Data.untwistedDescentPair} {lean New.Data.descentPair}

## Proof
1. The specialised determinant of a column `l` at `τ` has weight one column of height `h(l)` at `τ` and, for small specialisations, squared norm at most `(M⁹)^(12m + 1)` (one determinant). So the product has the sum of these weights and the product of these bounds. {lean lines 526-534}
2. The sum of the weights is `μ⁺`: below `r₊` each height `h` occurs at `τ` once for each of its `colsPlus τ h` columns, and `r₊` occurs `Δ′` times, which is `colsPlus τ r₊`, with no columns above `r₊`. {lean lines 535-543}
3. Reading in the first columns, specialising and applying `φ` commute with the product, so the specialised product is the product of the specialised determinants. The bounds multiply to `M⁹` to the power `(12m + 1)` times the number of determinants. {lean lines 544-545}

## About this proof
This gives the weight and size of the polynomial map `ζ`, the coordinates of `P_V` in the columns `X`. Its users read off the coordinates (`toPoly_comp_eval_stackedDetProdCoords`) and bound their squared norm (`weylNormSq_comp_eval_stackedDetProdCoords_le`). The weight is the point: each determinant contributes one column, so the product, one determinant per column of `μ⁺`, has weight exactly `μ⁺`, while the bounds multiply, one factor `(M⁹)^(12m + 1)` per determinant.

## Not opened
- The proof of the bound for one determinant, and the computation of the column counts of the descent pair from the target parameter.
- The definitions of the Weyl module, its basis and its Gram norm, beyond the words above.
