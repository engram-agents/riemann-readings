## What this proof uses
- Standing assumptions: a shape `𝔰` with `ϱ` hyperbolic planes, and `G₁ = U(J₁)`, the group of `u` with `uᴴ J₁ u = J₁` for the Gram matrix `J₁`; reals `P`, `σ`; a curve `p` of complex square matrices of size `ϱ + 1` with derivative `p′` at `σ`; `h ∈ G₁`. Matrix norms are operator norms. {lean New.RealPlace.exists_hasDerivAt_gramSection_mul_norm_le} {lean New.Shape.G₁} {lean New.Shape.J₁} {lean New.Shape.FrameMatrix} {lean New.Shape.BesselIndex}
- The hypotheses: `8 ≤ P`; `4 ‖p′‖ ≤ P²`; `p(σ)` is bounded in the cell by `P`; `‖h‖ ≤ P^20`. {lean New.RealPlace.exists_hasDerivAt_gramSection_mul_norm_le}
- The cell: `Y` is bounded in the cell by `P` if it lies in the open cell `Ω` (invertible, with `|ξ| < 1` for `ξ` the last diagonal entry of `Y⁻¹`) and `‖Y‖`, `‖Y⁻¹‖` and `1/ν(Y)` are at most `P`, where `ν(Y)² = 1 − |ξ|²`. For `Y ∈ Ω`, `γ_Y = gramSection Y` is an element of `G₁`. {lean New.RealPlace.IsBoundedInCell} {lean New.Shape.openCell} {lean New.RealPlace.gramSection}
- Inverse norm: for a hermitian involution `J` and `u` in `U(J)`, `‖u⁻¹‖ = ‖u‖`; `J₁` is one, so this holds in `G₁`. {lean New.U.norm_inv} {lean New.RealPlace.isHermitianInvolution_J₁}
- The section matrix (4.3.120, 4.3.121): for `Z ∈ Ω` the matrix of `γ_Z` is the section matrix `S(Z) = sectionMatrix Z Zᴴ`, and so is the matrix of `γ_Y` for all `Y` near `Z`. {lean New.RealPlace.coe_gramSection} {lean New.RealPlace.gramSection_eventuallyEq} {lean New.RealPlace.sectionMatrix}
- Differentiability (4.3.95): `Y ↦ S(Y)` is real differentiable at every point of `Ω`. {lean New.RealPlace.differentiableAt_sectionMatrix}
- Bounds on the section matrix (4.3.110): if `4 ≤ T` and `Z` is bounded in the cell by `T`, then `‖S(Z)‖ ≤ T^18` and the real derivative of `S` at `Z`, a linear map, has operator norm at most `T^25`. {lean New.RealPlace.IsBoundedInCell.norm_sectionMatrix_le}

## Proof
1. `p(σ)` lies in `Ω`; let `D` be the real derivative of `S` at `p(σ)`. As `4 ≤ P`, 4.3.110 with `T = P` gives `‖S(p(σ))‖ ≤ P^18` and `‖D‖ ≤ P^25`. {lean lines 196-200}
2. By 4.3.95 and 4.3.121, `Y ↦ γ_Y`, as a matrix, has derivative `D` at `p(σ)`. {lean lines 201-203}
3. Let `g = γ_{p(σ)} h` and `g′ = D(p′) h`. By the chain rule, `τ ↦ γ_{p(τ)} h` has derivative `g′` at `σ`. {lean lines 204-207}
4. By the inverse norm, then 4.3.120, `‖g⁻¹‖ = ‖g‖ ≤ ‖S(p(σ))‖ ‖h‖ ≤ P^18 · P^20`. {lean lines 208-209}
5. As `4 ‖p′‖ ≤ P²`, `‖p′‖ ≤ P²` and `‖g′‖ ≤ ‖D‖ ‖p′‖ ‖h‖ ≤ P^25 · P^2 · P^20`. {lean lines 210-212}
6. Take `A = g⁻¹ g′`. Then `g A = g′` is the derivative, and `‖A‖ ≤ ‖g⁻¹‖ ‖g′‖ ≤ P^38 · P^47 = P^85`. {lean lines 213-214}

## About this proof
This is the bound on logarithmic derivatives that the chain rule for words (4.3.181) uses along lines of matrices. The section `Y ↦ γ_Y` is real differentiable at every point of the open cell, and on matrices bounded in the cell by `P` its value and its derivative are bounded by powers of `P`. The inverse costs nothing extra, as `G₁` preserves a form whose Gram matrix is a hermitian involution.

## Not opened
- The proofs of the bounds on the section matrix, of its differentiability, of 4.3.120 and 4.3.121, and of the inverse norm.
- The definitions of the open cell, the section matrix and `G₁`, beyond the words above.
