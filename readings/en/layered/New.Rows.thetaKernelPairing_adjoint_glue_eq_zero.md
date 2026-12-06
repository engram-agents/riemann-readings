## What this proof uses
- Standing assumptions: admissible data `D` with principal level `M = D.M`, a lift index `j` and a twist `ϑ` (1.3.244); the hermitian space `W_j` of lift `j`, the space `V_j = V″ ⊕ V°` and the definite space `V°`. {lean New.Rows.thetaKernelPairing_adjoint_glue_eq_zero} {lean New.Data.Twist}
- Tuples (6.2.303, 6.2.100, 6.2.82): a tuple `ζ` of forms on `V°` has one copy for each choice `i`; the copy `ζ(i, ·)` is a form `u` on `V°`, the table of its values `u(c)` at the classes `c` of `U(V°)` at principal level `ϖ²`, `ϖ = D.piM` (2.2.119), with representatives `h° = c.out`, and inner products of tuples are plain sums over `(i, c)`. {lean New.Data.FormTuples} {lean New.Data.ChoiceIndex} {lean New.Data.SecondFactorClasses}
- The maps (5.1.7, 6.2.333): `Θ_ϑ` is the theta lift at the twist `ϑ` from good forms on `W_j` to forms on `V_j`, and `glue_ϑ` the gluing map from tuples of forms on `V°` to forms on `V_j`, with adjoint `glue_ϑ*`. {lean New.Data.goodLift} {lean New.Rows.glue}
- False lifts (6.1.17, 3.2.212): at a finite place `w`, `w̄ ≠ w`, off the level of the pair of `ϑ` and `j`, the false lifts are the forms on `V_j` in the image of `e₀` (the sum of the idempotents of the good tuple families) that are killed by the Hecke polynomial operator at `w`, taken at the lift's Hecke root at `w`, and are orthogonal to the range of `Θ_ϑ`. {lean New.DescentPair.falseLiftsAt} {lean New.Data.e₀}
- The pairing with the theta kernel (6.2.294): for a form `u` on `V°` and `g ∈ U(W_j)`, `⟨u, θ°(g, ·)⟩` is the sum over the classes `c` of the theta kernel of `(W_j, V°)` at `(g, c.out)`, of weight `μ⁻`, with a fixed character, datum the indicator of the inclusion of `W_j` in `V°` modulo `ϖ²`, and polynomial that of the conjugate of `u(c)`; it is conjugate-linear in `u`. {lean New.Data.thetaKernelPairing} {lean New.Rows.kernelVector}
- Bilinearity (`modKernelBilin_apply`): the theta kernel at `(g, h°)` is bilinear in its datum and its polynomial. {lean New.modKernelBilin_apply}
- The period formula (6.2.334): for a form `φ` on `V_j` and a tuple `ζ`, `⟨ζ, glue_ϑ* φ⟩` is `M^(l₁)` times the sum over the choices `i`, the classes `c` and the classes `h` of `U(V″)` at a level fixed by `i` of `⟨φ″_i(h) · ζ(i, c), φ((h, c.out) 𝗀_i)⟩`, with `φ″_i` the first factor (6.2.322), not a component of `φ`, `𝗀_i` the matrix of the lattice of `i`, and `l₁` an exponent. {lean New.Rows.inner_adjoint_glue} {lean New.Rows.firstFactor} {lean New.Rows.glueLattice}
- Slices of false lifts vanish (6.2.357): for a false lift `φ` at such a `w`, a lattice with matrix `𝗀`, a finite point `h` of `U(V″)`, a vector `y` of weight `μ⁺` on `V″` and `g ∈ U(W_j)`, the sum over the classes `c` of `⟨y · θ̄°(g, c.out), φ((h, c.out) 𝗀)⟩` is `0`, where `θ̄°` is the conjugate kernel, with any character and any datum modulo `ϖ²`. {lean New.Rows.sum_slice_eq_zero_of_mem_falseLiftsAt}

## Proof
1. Argue classically. {lean lines 959-959}
2. For each class `c`, `θ̄°(g, c.out)` is a vector, the conjugate of the theta kernel vector of `(W_j, V°)` at `(g, c.out)`. The plan: the conjugate of the pairing is an inner product with `glue_ϑ* φ`, and the period formula turns it into slices of `φ`. {lean lines 960-965}
3. For the fixed `i`, let `ω` be the tuple with `ω(i, c) = θ̄°(g, c.out)` for every `c`, and `0` in every other copy. {lean lines 966-966}
4. For each choice `i′` and finite point `h` of `U(V″)`, the sum over `c` of `⟨φ″_{i′}(h) · ω(i′, c), φ((h, c.out) 𝗀_{i′})⟩` is `0`: for `i′ = i` it is a slice of `φ` with `y = φ″_i(h)`, a vector of weight `μ⁺`, and for `i′ ≠ i` every term is `0`. {lean lines 967-974}
5. It suffices that the conjugate of the pairing is `0`. {lean lines 975-975}
6. Expanding the kernel by bilinearity, that conjugate is `Σ_c ⟨θ̄°(g, c.out), (glue_ϑ* φ)(i, c)⟩`, which is `⟨ω, glue_ϑ* φ⟩` as `ω` vanishes off the copy `i`. {lean lines 976-986}
7. By the period formula this is `M^(l₁)` times a sum over `i′`, `c` and `h`. After exchanging the sums over `c` and `h`, each inner sum over `c`, times the weight of its class `h`, is `0` by step 4. {lean lines 987-993}

## About this proof
The conjugate of the pairing of a copy of `glue_ϑ* φ` with the theta kernel is an inner product of tuples: with the tuple `ω` that carries the kernel's values in that copy and `0` elsewhere. The period formula unfolds that inner product into slices of `φ` along the lattices of the choices, each pairing the kernel's values over the classes of `U(V°)` with `φ`. The vanishing of those slices for a false lift, the substance, is the slice lemma 6.2.357; here it is only reassembled. Its user is 6.2.365, which shows that gluing the period lift lands orthogonal to the false lifts.

## Not opened
- The proofs of the period formula and of the slice lemma.
- The definitions of the theta kernel, the first factor, the lattices of the choices and the Hecke polynomial operator, beyond the words above.
