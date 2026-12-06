## What this proof uses
- Standing assumptions: a shape `𝔰` with group `G₁`, matrices of size `r`; finite types `I`, `L`; functions `V w : G₁ → ℂ^I`, one for each word `w` over `L`; reals `P`, `Λ` and a time `s`; a complex `(ϱ + 1) × (ϱ + 1)` matrix `Z`; a curve `p` of such matrices with derivative `p′`; `k ∈ G₁`. {lean New.RealPlace.HasDerivWords.exists_hasDerivAt_gramSection_mul} {lean New.Shape.G₁}
- The hypotheses: `HasDerivWords V Λ`; `8 ≤ P`; every `Y` at distance less than `P⁻⁶` from `Z` is bounded in the cell by `P` (operator norm throughout); `p` has derivative `p′` at every time, with `4 ‖p′‖ ≤ P²`; `p(s)` is at distance less than `P⁻⁶` from `Z`; `‖k‖ ≤ P^20`. {lean New.RealPlace.HasDerivWords.exists_hasDerivAt_gramSection_mul}
- Derivatives of words: `HasDerivWords V Λ` says that for every word `w`, curve `γ` in `G₁`, matrices `X(σ)` and reals `C`, `τ`, if near `τ` the curve has derivative `γ(σ) X(σ)` with `‖X(σ)‖ ≤ C`, then `V w ∘ γ` is differentiable at `τ`, with derivative of norm at most `Σ_l Λ C ‖V (l :: w)(γ(τ))‖`. {lean New.RealPlace.HasDerivWords}
- The cell: `Y` is bounded in the cell by `P` if it lies in the open cell `Ω` (invertible, with `|ξ| < 1` for `ξ` the last diagonal entry of `Y⁻¹`) and `‖Y‖`, `‖Y⁻¹‖` and `1/ν(Y)` are at most `P`, where `ν(Y)² = 1 − |ξ|²`. For `Y ∈ Ω`, `γ_Y = gramSection Y` is the element of `G₁` whose matrix is the section matrix of `Y`. {lean New.RealPlace.IsBoundedInCell} {lean New.Shape.openCell} {lean New.RealPlace.gramSection}
- Logarithmic derivatives (4.3.177): if `8 ≤ P`, `p` has derivative `p′` at `σ` with `4 ‖p′‖ ≤ P²`, `p(σ)` is bounded in the cell by `P` and `‖k‖ ≤ P^20`, then `τ ↦ γ_{p(τ)} k` has derivative `γ_{p(σ)} k · A` at `σ` for a matrix `A` with `‖A‖ ≤ P^85`. {lean New.RealPlace.exists_hasDerivAt_gramSection_mul_norm_le}

## Proof
1. Let `γ(σ) = γ_{p(σ)} k`, a curve in `G₁`. {lean lines 330-330}
2. At every `σ` with `p(σ)` at distance less than `P⁻⁶` from `Z`, `p(σ)` is bounded in the cell by `P`, so logarithmic derivatives give a matrix `A` with `γ′(σ) = γ(σ) A` and `‖A‖ ≤ P^85`. {lean lines 331-334}
3. Choose such a matrix `X(σ)` at each such `σ`. {lean lines 335-335}
4. As `p` is continuous at `s` and `p(s)` lies in the open ball about `Z`, so does `p(σ)` for `σ` near `s`. So `HasDerivWords V Λ` with `C = P^85` gives the derivative at `s` and its bound. {lean lines 336-337}

## About this proof
This is the chain rule behind the Sobolev bound on the open cell. Along a line of matrices, the curve `σ ↦ γ_{p(σ)} k` in `G₁` has logarithmic derivative of norm at most `P^85`, so the derivative of `V w` along it is bounded by the words one letter longer, with that loss. Its user, the integral bound over the cell (4.3.184), applies it along its coordinate lines.

## Not opened
- The proof of the logarithmic derivative bound.
- The definitions of the shape's group, the open cell and the section matrix, beyond the words above.
