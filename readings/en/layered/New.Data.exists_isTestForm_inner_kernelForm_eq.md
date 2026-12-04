## What this proof uses
- Standing assumptions: admissible data `D` with field `E`; a prime `ℓ` with an embedding `ℂ → ℂ_ℓ`; a main pair `p` for `j`, with point `z`; a twist `ϑ`, with `ℓ` prime to its norm; `𝒳` the lift data of `p` at `ϑ`, whose `2z` indices form blocks of `12`, `4`, `4` and `2z − 20`, and `λ_τ` its row length at the infinite place `τ`. {lean New.Data.exists_isTestForm_inner_kernelForm_eq} {lean New.Data.CriticalPair.IsMainPair} {lean New.LValueData}
- Empty rows and values (6.4.36, 6.4.42): the pairs `q₁`, `q₂`, `q₃` have empty rows on blocks of `2z − 20`, `4` and `4` indices; `I_q(ϑ)` is the algebraic part of the `L`-value of `q` at `ϑ`, times an integer clearing stabilisers and denominators. {lean New.Data.CriticalPair.HasEmptyRow} {lean New.Data.CriticalPair.integralAlgebraicPart}
- Test forms (6.1.19): forms integral above `ℓ` and orthogonal to the false lifts. {lean New.DescentPair.IsTestForm}
- A fixed vector (6.2.136): for `α` a monomial in the 12 rows of the first block, of degree `λ_τ` at each `τ`, some integer vector `v` has Fock polynomial of its conjugate `∏_τ λ_τ! / α!` times that monomial, and, over every field of characteristic zero, the action on the Weyl module fixes `v` under every family whose first-block columns are those of the identity. {lean New.Rows.exists_int_weylRep_invariant_fockPoly_eq_smul_monomial}
- Point forms (6.4.147, 6.4.148): `Ω(h₁, h₂, h₃)` is the point form at `diag(1, h₂, h₃, h₁)` with `v` above and `y₀` on the first block and a basis vector on each other block. For the statement's characters, its pairing with the kernel of `𝒳` at `g` is `∏_τ λ_τ! / α!` times `θ_χ(g)` and the kernels at `(g, h₂)`, `(g, h₃)`, `(g, h₁)` of `q₂` at `ϑ` and of `q₃`, `q₁` at `1`. {lean New.Data.testColumn_injective} {lean New.Data.inner_pointForm_kernelForm}
- Class sums (6.4.142): for a pair `q` with an empty row on a block of `s` indices, the class sum over it, weighted by the lift of `q` at `ϑ`, stays in any module over the valuation ring holding every value summed, if `ℓ` is prime to the norm of `ϑ`. {lean New.Data.CriticalPair.trivialLiftClassSum_mem}
- Summing out (6.4.143): for such `q`, if a conjugate-linear `ψ` sends each value at `h` to the same multiple of each coordinate of the block kernel at `(g, h)`, `h₀ V^s ψ` of the class sum is that multiple of `I_q(ϑ)`. {lean New.Data.CriticalPair.smul_apply_trivialLiftClassSum}
- A test form (6.4.149): the class sum over `h₁` of the point forms, weighted by the untwisted lift of `q₁`, is a test form when `v` is fixed as above. {lean New.Data.isTestForm_trivialLiftClassSum_pointForm}

## Proof
1. The trivial character has norm `1`, prime to `ℓ`. The fixed vector (6.2.136) gives `v`, with Fock polynomial `∏_τ λ_τ! / α!` times the monomial `α`. {lean lines 598-604}
2. Let `Ω(h₁, h₂, h₃)` be the point forms with that vector; by 6.4.148, the pairing of each with the kernel of `𝒳` at `g` factors over the four blocks. {lean lines 605-620}
3. For fixed `h₂` and `h₃`, the class sum over `h₁`, weighted by the untwisted lift of `q₁`, is a test form (6.4.149). {lean lines 621-625}
4. Let `Ξ` be the class sum over `h₂`, weighted by `q₂` at `ϑ`, of the class sums over `h₃`, weighted by `q₃`, of these forms. As `ℓ` is prime to both norms, the two outer sums keep integrality above `ℓ` and orthogonality to the false lifts (6.4.142). {lean lines 626-632}
5. Summing out the three blocks in turn (6.4.143) replaces each block's kernel by its value `I_{q₂}(ϑ)`, `I_{q₃}(1)` or `I_{q₁}(1)`, each time with a factor `h₀ V^s`; the three sizes add up to `2z − 12`. {lean lines 633-638}

## About this proof
This is the seesaw step of the lower bound 6.4.154. The indices of `p` are split into four blocks, and the test form is built so that its pairing with the kernel of `𝒳` factors along them: a point form at a block diagonal point, whose vector reads off the coefficient of `α` on the first block, is summed over the last three blocks against the lifts of `q₂`, `q₃` and `q₁`. Each sum turns its block's theta kernel into the integral value of that pair, and the first block keeps the theta kernel `θ_χ`. Its user, 6.4.154, sums this pairing once more over the classes to reach the twisted lift itself.

## Not opened
- The proofs of 6.2.136, 6.4.142, 6.4.143, 6.4.148 and 6.4.149.
- The definitions of point forms, class sums, theta kernels, the lifts of pairs, the vacuum scale and test forms, beyond the words above.
