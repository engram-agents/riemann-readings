## What this proof uses
- Standing assumptions: a CM field `E` with a primitive 5040th root of unity; admissible filling data `S` over `E` with level `M = S.M`; `ϱ` hyperbolic planes and `n = ϱ + 1` the length of the frame; a class `c`, an index `j ≤ ϱ + 1`, and an `n × n` matrix `Z` over `E`. {lean New.Filling.IsFrameSet.encard_le_of_sharedVectors_eq}
- Frame sets: a set `B` of terms `p = (c′, γ_p)` is a frame set for `c` when its terms are near, each lies over some block `(c, s, c′)`, and two of them whose frames agree after moves by elements of `U⁰_c`, the group of rational unipotent elements of level `M` for `c` that fix the standard frame, are equal. {lean New.Filling.IsFrameSet} {lean New.Filling.classUnipotent₀}
- Ranks and products: `Z(γ)` is the matrix of products of the standard frame with its image under `γ`; a term of cell rank `j` (`HasCellRank`) has nonzero leading minor of order `j` of `Z(γ)`. These entries are algebraic integers for a term of a frame set (4.5.387). {lean New.Filling.frameProducts} {lean New.Filling.HasCellRank} {lean New.Filling.IsFrameSet.isIntegral_frameProducts}
- Shared vectors and parts in `X₀`: `σ(γ)` is the `ϱ × n` matrix whose columns before `j` are `0` and whose others are the isotropic coordinates of those of the image of the standard frame under `γ` times `adj Y`, `Y` the first `j` rows of `Z(γ)` completed by rows of `1`; `F(γ)` is the matrix of the coordinates in `X₀` of the images of the frame vectors under `γ`. {lean New.Filling.sharedVectors} {lean New.Filling.framePartX₀}
- The modulus: `μ′` is an idele equal to `S.frameModulus j Z = M det(Y Yᴴ)`, `Y` the first `j` rows of `Z` completed by rows of `1`; `[·] = genIndex` is the generalised index. If `Z` is integral, `μ′` lies in `Ô E`, the integral finite adeles (4.5.377). {lean New.Filling.frameModulus} {lean New.genIndex} {lean New.Filling.frameModulus_mem_integralAdeles_of_isIntegral}
- Rows of a translated frame: for a term `γ` and a class `c′`, `R(γ, c′)` is the `ϱ × n` matrix of the first `ϱ` rows of the frame of `h_c⁻¹ γ h_{c′}`, `h_c`, `h_{c′}` the class representatives. If `γ` lies over a block `(c, s, c′)`, these rows lie in `Ô^n` (4.4.183). {lean New.frameImage} {lean New.Filling.translateByClassReps} {lean New.Filling.termsOver.isIntMatrix_translateByClassReps} {lean New.intVectors}
- Moves (4.5.382, 4.5.383, 4.5.108, 4.5.109): a move `u ∈ U⁰_c` fixes the standard frame, so `u γ` lies over the same block as `γ`, `Z(u γ) = Z(γ)`, and, if `γ` has cell rank `j`, `σ(u γ) = σ(γ)`. {lean New.Shape.Form.besselU0} {lean New.Filling.mem_besselU0_of_mem_classUnipotent₀} {lean New.Filling.mul_mem_termsOver_of_mem_classUnipotent₀} {lean New.Filling.frameProducts_mul_of_mem_besselU0} {lean New.Filling.HasCellRank.sharedVectors_mul_of_mem_besselU0}
- Equal frames (4.5.392): let `γ`, `γ′` have the same integral `Z(γ) = Z(γ′) = Z` with nonzero leading minor of order `j`, `σ(γ′) = σ(γ)` and `F(γ′) = F(γ)`. If for some classes `c′`, `c″` each row of `R(γ′, c″) − R(γ, c′)` lies in `μ′ Ô^n`, some `v ∈ U⁰_c` carries the frame of `γ` to the frame of `γ′`: the images of the standard frame under `v γ` and `γ′` are equal. {lean New.Filling.exists_frameImage_mul_eq_of_sub_mem}
- Indices (4.4.289, 4.4.290): for an idele `μ′` in `Ô E`, the index of `μ′ Ô^n` in `Ô^n` is `[μ′]^n`, and it is not `0`. {lean New.submoduleIndex} {lean New.Filling.submoduleIndex_smul_intVectors} {lean New.Filling.submoduleIndex_smul_ne_zero}
- Colouring (4.5.380): let each element of `A` carry a family of vectors of `K′`, indexed by `ι`, with `K ∩ K′` of finite index in `K′`. If every nonempty subset whose families agree modulo `K` has at most `w` elements, `A` has at most `[K′ : K ∩ K′]^(#ι) w`. {lean New.Filling.encard_le_of_colouring}
- The conclusion: a frame set `B` for `c` whose terms have cell rank `j`, matrix of products `Z` and one `σ`, with moves `u_p ∈ U⁰_c` after which all `F(u_p γ_p)` agree, has at most `[μ′]^(n ϱ)` terms. {lean New.Filling.IsFrameSet.encard_le_of_sharedVectors_eq}

## Proof
1. The plan: a term is determined by the first `ϱ` rows of its moved frame modulo `μ′`. If `B` is empty, there is nothing to prove; otherwise take a term `p₁ ∈ B`. {lean lines 282-283}
2. The empty case is immediate. {lean lines 284-284}
3. Write `Z = Z(γ_{p₁})`. {lean lines 285-285}
4. `Z` is integral, by 4.5.387 at `p₁`. {lean lines 286-287}
5. Each move `u_p` fixes the standard frame. {lean lines 288-289}
6. So `Z(u_p γ_p) = Z(γ_p) = Z` for every `p ∈ B`. {lean lines 290-292}
7. As `Z` is integral, `μ′` lies in `Ô E`. {lean lines 293-294}
8. To each term `p = (c′, γ_p)` attach the rows `R_p = R(u_p γ_p, c′)`. {lean lines 295-296}
9. Each row of `R_p` lies in `Ô^n`: `u_p γ_p` lies over the same block `(c, s, c′)` as `γ_p`, and 4.4.183 applies. {lean lines 297-301}
10. If each row of `R_q − R_p` lies in `μ′ Ô^n`, then `p = q`. {lean lines 302-313}
    1. The moved terms have the same shared vectors: `σ(u_q γ_q) = σ(γ_q) = σ(γ_p) = σ(u_p γ_p)`: the outer equalities as both have cell rank `j`, the middle one as all terms have one `σ`. {lean lines 305-307}
    2. The moved terms have the same integral `Z`, nonzero leading minor of order `j` (the cell rank of `p₁`) and the same part in `X₀`, so equal frames gives `v ∈ U⁰_c` that carries the frame of `u_p γ_p` to that of `u_q γ_q`. {lean lines 308-312}
    3. `v u_p` and `u_q` are moves, so the frame set gives `p = q`. {lean lines 313-313}
11. Colour the terms by `R_p` modulo `K = μ′ Ô^n`, with `K′ = Ô^n` and the `ϱ` rows as index set; the rows lie in `K′` (step 9), and the index is not `0` (4.4.290). By step 10 each colour has at most one term, so `B` has at most `[μ′]^n` to the power `ϱ` terms, which is `[μ′]^(n ϱ)`. {lean lines 314-322}

## About this proof
This counts a frame set whose terms agree, after their moves, in everything but the part of the frame in the isotropic space. After the moves they have the same products, the same shared vectors and the same part in `X₀`, so what can still differ is the part in the isotropic space: the first `ϱ` rows of the frame, read in the lattice basis of the classes; these rows are integral (step 9). Equal frames (4.5.392) says that two terms whose rows agree modulo `μ′` differ by one more move, and the frame set then makes them equal. So the terms inject into `(Ô^n / μ′ Ô^n)^ϱ`, which has `[μ′]^(n ϱ)` elements, and colouring with one term per colour gives the bound. Its user is 4.5.394 (`IsFrameSet.encard_le_of_framePartX₀_eq`).

## Not opened
- The proofs of 4.4.183, 4.4.289, 4.4.290, 4.5.108, 4.5.109, 4.5.377, 4.5.380, 4.5.382, 4.5.383, 4.5.387 and 4.5.392.
- The definitions of near terms, blocks, moves, frames, cell rank, `U⁰_c`, shared vectors, the class representatives and the generalised index, beyond the words above.
