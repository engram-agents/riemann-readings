## What this proof uses
- Standing assumptions: nonempty finite index sets `R` (rows) and `C` (columns) with signs `ε`, `ε′`; a finite set `ι` of variables with signs `η`; dual pair data `T`; doubled parameters `l` and `l′`; a joint harmonic `Φ`; `v_P` the Fock vector of a polynomial `P`. {lean New.OscillatorPair.exists_bump_integratedRep_eq} {lean New.Fock.polyVector}
- Oscillator pairs and joint harmonics, as in the fixed-vector lemma: `π` of `U(ε)` and `π′` of `U(ε′)` commute on the Fock space of `ι`, with derivatives the row action `ρ` and the column action `ρ′`; `l`, `l′` match and `Φ ≠ 0` is harmonic and highest of the weights `μ`, `μ′` of the two lowest `K`-types. {lean New.OscillatorPair} {lean New.IsJointHarmonic}
- Kernels and bumps: `π(F) = ∫ F(g) π(g) dg`, `dsKernel l` is the discrete-series kernel, and a bump `α` is a smooth compactly supported function on `U(ε′)`; `y ↦ α(y⁻¹) F(y)` is integrable for a bump and continuous `F`. {lean New.integratedRep} {lean New.DiscreteSeries.Bumps} {lean New.DiscreteSeries.integrable_bump_inv_smul}
- Gaps: matched parameters give `l` the gap `500 |R|³ + A` for every `A ≤ |ι|`, and `l′` the same for `C` by the swap; a gap of `l` is one of `−l`, and then the lowest `K`-type of `−l` is `−μ`. {lean New.IsMatch.hasLargeGap} {lean New.IsJointHarmonic.swap} {lean New.HCParam.HasGap.neg} {lean New.lowestKType_neg}
- Operators of a representation: if `π` is unitary of exponent `A` and `F(g) ‖g‖^A` is integrable (as for bumps), a continuous linear map `L` takes `π(F) y`, for a vector `y`, to `∫ F(g) L(π(g) y) dg`. {lean New.map_integratedRep}
- Integration by parts: with `ψ` the generator for `−l`, there is a linear `Op` from the module that `ψ` generates to operators with `π(dsKernel l) = Op ψ` and, for every matrix `Y`, every `h` in the module and every `P`, `Op h (v_{ρ(Y) P}) = −Op (Y·h) (v_P)`, `Y·h` the right derivative of `h` along `Y`. {lean New.exists_integration_by_parts} {lean New.HCParam.dsGenerator} {lean New.HCParam.dsAction}
- The generator is `K`-highest of the weight of the lowest `K`-type of `−l`. {lean New.isKHighest_dsGenerator} {lean New.HCParam.IsKHighest}
- Convolution: for continuous `F`, `smear F α` is `g ↦ ∫ α(y⁻¹) F(g y) dy`; for `Z` in the Lie algebra, `s ↦ smear F α (exp(s Z))` has derivative at `0` the value at `1` of `smear F (Z α)`, `Z α` the right derivative of `α`; and `exp(s Z)` has derivative `exp(s Z) Z`. {lean New.DiscreteSeries.smear} {lean New.DiscreteSeries.hasDerivAt_smear} {lean New.DiscreteSeries.bumpDeriv} {lean New.hasDerivAt_expU}
- Every complex matrix is `Z₁ + i Z₂` with `Z₁`, `Z₂` in the real Lie algebra of the unitary group. {lean New.eq_unitaryLiePart_add_I_smul}
- The kernel of `l′` reproduced: there is a bump `α` with `∫ α(y⁻¹) dsKernel l′(y⁻¹ g) dy = dsKernel l′(g)` for all `g`. {lean New.HCParam.HasLargeGap.exists_bump_conv_dsKernel}
- The fixed vector: `π′(h)` fixes `π(dsKernel l) v_Φ` for every `h` with `h ∗ dsKernel l′ = dsKernel l′` and `h(g) ‖g‖^|ι|` integrable. {lean New.OscillatorPair.integratedRep_integratedRep_eq_self}
- The derived action: along `P ↦ π(dsKernel l) v_P`, the derivative of `π′` is `ρ′`. {lean New.OscillatorPair.isDerivedAction_integratedRep}
- Off the cone: if `Q` is `K`-highest of a weight `ν` with `ν − μ` outside the cone of the positive roots, then `π(dsKernel l) v_{ρ(Y) Q} = 0` for every matrix `Y`. {lean New.OscillatorPair.integratedRep_oscRows_eq_zero} {lean New.HCParam.rootCone}
- Howe's argument: a space `G` of polynomials that is stable under `ρ′`, contains `Φ`, and contains (a) `ρ(Y) Q` for `Q` as in the last item, (b) every `E_qp P`, `E_qp = ρ(e_qp)` for the matrix unit `e_qp` and rows `p`, `q`, with `ε p = ε q`, `l q < l p`, (c) every `E_pp P − μ_p P`, is every polynomial. {lean New.IsJointHarmonic.howe_argument} {lean New.GlModule.E}

## Proof
1. Let `j(P) = π(dsKernel l) v_P`; `π′` is unitary of exponent `|ι|`. {lean lines 738-743}
2. By the gap of `l`, integration by parts gives `Op` with `π(dsKernel l) = Op ψ`; by the gap of `−l`, `ψ` is `K`-highest of the weight of the lowest `K`-type of `−l`, which is `−μ`. {lean lines 744-754}
3. Let `S(α) = ∫ α(y⁻¹) π′(y) j(Φ) dy`, the value at `1` of the convolution of `g ↦ π′(g) j(Φ)` with `α`. By the operators of `π′`, `π′(g ↦ α(g⁻¹)) j(Φ) = S(α)` for every bump `α`. {lean lines 755-759}
4. It suffices that the polynomials `P` with `j(P)` in the image of `S` are all polynomials: then `j(P) = S(α) = π′(g ↦ α(g⁻¹)) j(Φ)`. {lean lines 760-762}
5. Apply Howe's argument to this space `G`. {lean lines 763-802}
   1. Stable under `ρ′`: if `j(P) = S(α)`, the orbit `g ↦ π′(g) j(P)` is the convolution with `α`, so at `s = 0` the derivative of `π′(exp(s Z)) j(P)` is `j(ρ′(Z) P)` and `S(Z α)`; a general `Y` is `Z₁ + i Z₂`. {lean lines 764-780}
   2. Contains `Φ`: a bump `α` reproducing `dsKernel l′`, by the gap of `l′`, gives `π′(g ↦ α(g⁻¹))` fixing `j(Φ)`, so `j(Φ) = S(α)`. {lean lines 781-787}
   3. Condition (a): off the cone, `j(ρ(Y) Q) = 0 = S(0)`. {lean lines 788-791}
   4. Condition (b): by parts `j(E_qp P) = −Op(E_qp ψ)(v_P)`, and `E_qp` with `l q < l p` is a compact raising operator for `−l`, which kills `ψ`. {lean lines 792-796}
   5. Condition (c): by parts `j(E_pp P − μ_p P) = −Op(E_pp ψ + μ_p ψ)(v_P) = 0`, as `ψ` has weight `−μ`. {lean lines 797-802}

## About this proof
For an oscillator pair `π`, `π′` and a joint harmonic `Φ`, this shows that every projected polynomial `π(dsKernel l) v_P` is a smeared copy `π′(g ↦ α(g⁻¹)) π(dsKernel l) v_Φ` of the projected harmonic, with a bump `α` on the second group. The Lean source uses it in place of Howe's duality theorem for real unitary pairs, and proves it through Howe's argument instead of irreducibility: the polynomials whose projection is such a smear form a space that is stable under the columns, holds `Φ`, and holds the three kinds of images the argument needs; each of those images projects to zero. Integration by parts moves the row operators onto the generator `ψ`, where weights and raising operators decide. Its user is the half-edge lemma (`isHalfEdge_of_oscillatorPair`), which builds bumps on a product of groups from these.

## Not opened
- The proofs of Howe's argument, integration by parts, the fixed vector, the derived action, the off-cone vanishing, the bump reproducing the kernel and the derivative of the convolution.
- The definitions of the Fock space, the oscillator representations, the module that `ψ` generates and the cone of the positive roots, beyond the words above.
