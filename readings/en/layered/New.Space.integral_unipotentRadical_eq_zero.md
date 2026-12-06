## What this proof uses
- Standing assumptions: a CM field `E`, a finite nonempty index set with signs `s`, and a hermitian space `W` over `E` with a point; `G = G_∞ × G_f` its adelic unitary group, `G_∞` the product over the infinite places `w` of the unitary groups of `diag(s)`, and `Γ` the group of rational points of `W` in `G`. {lean New.Space.integral_unipotentRadical_eq_zero} {lean New.Space} {lean New.G} {lean New.GInf} {lean New.Space.Γ}
- The data of the lemma: an adelic square matrix `A` with `Aᴴ J A = 0` for the standard form `J` and with nonzero component `A_w` at every infinite place `w`; a cusp kernel `𝔨` of order `B` on `G_∞`; a continuous `F : G → ℂ` with `|F| ≤ C`, fixed by right convolution with `𝔨`; `g ∈ G` and a real point `y ∈ G_∞`. {lean New.IsCuspKernel} {lean New.realConv}
- The radical (unipotentRadical): `𝒰` is the set of `u ∈ G` that fix the columns of `A` and satisfy `pᴴ J (u p′) = pᴴ J p′` for all adelic square matrices `p`, `p′` with `Aᴴ J p = Aᴴ J p′ = 0`. {lean New.unipotentRadical} {lean New.mem_unipotentRadical_iff}
- Hypotheses on `𝒰`: `Γ ∩ 𝒰` has finite covolume in `𝒰`, and `h ↦ F(g h)` is left invariant under `Γ ∩ 𝒰`. {lean New.Space.integral_unipotentRadical_eq_zero}
- Integrals over `(Γ ∩ 𝒰) \ 𝒰` are against the quotient measure `ν`: the Haar measure of `𝒰` weighted by a measurable cutoff of mass one on each orbit of `Γ ∩ 𝒰`. {lean Subgroup.quotMeasure}
- Right convolution: `(𝔨 ∗ F)(h) = ∫_{G_∞} 𝔨(ξ) F(h (ξ, 1)) dξ`. {lean New.realConv}
- Unimodularity: a discrete subgroup of finite covolume in a locally compact second countable Hausdorff group forces its left Haar measure to be right invariant. `𝒰` is closed in `G`, so it is such a group, and `Γ ∩ 𝒰` is discrete in it, as `Γ` is in `G`. {lean New.isMulRightInvariant_of_finite_covolume} {lean New.isClosed_unipotentRadical}
- Fubini for right convolution: for `F` bounded measurable, `𝔨` integrable, an s-finite measure `μ` on a space `Z`, `c : Z → ℂ` integrable and `j : Z → G` measurable, `∫ c(ζ) (𝔨 ∗ F)(j(ζ)) dμ(ζ) = ∫_{G_∞} 𝔨(ξ) ∫ c(ζ) F(j(ζ)(ξ, 1)) dμ(ζ) dξ`. {lean New.integral_mul_realConv} {lean New.IsBoundedMeasurable.of_continuous}
- Right translation (identDistrib_orbitMeasure_mul_right): for a right invariant measure, right translation by a fixed element does not change the quotient integral of a measurable function invariant under the subgroup. {lean New.identDistrib_orbitMeasure_mul_right}
- Pairings at a place: `Aᴴ J A`, read at `w`, is `A_wᴴ diag(s) A_w`. {lean New.conjTranspose_map_evalInf_mul_signMatrix_mul}
- Dilations by `1` are in the radical: if each component `z_w` of `z ∈ G_∞` fixes the columns of `A_w` and satisfies `pᴴ diag(s) (z_w p′) = pᴴ diag(s) p′` for complex square matrices `p`, `p′` with `A_wᴴ diag(s) p = A_wᴴ diag(s) p′ = 0`, then `(z, 1) ∈ 𝒰`. {lean New.mk_one_mem_unipotentRadical} {lean New.dilationGroup}
- Cusp kernels kill such means: if each `A_w ≠ 0` has `A_wᴴ diag(s) A_w = 0`, and a bounded continuous `Ψ` on `G_∞` has `Ψ(z ξ) = Ψ(ξ)` for every `z` as in the line above, then `∫ 𝔨(ξ) Ψ(y ξ) dξ = 0` for every `y`. {lean New.IsCuspKernel.integral_mul_eq_zero}

## Proof
1. As `Γ ∩ 𝒰` has finite covolume, the Haar measure of `𝒰` is right invariant. Let `Ψ(η) = ∫ F(g v (η, 1)) dν(v)` for `η ∈ G_∞`: it is continuous by dominated convergence with the bound `C`, and bounded by `C ν(𝒰)`. {lean lines 229-242}
2. As `F = 𝔨 ∗ F`, Fubini for right convolution, with `Z = 𝒰`, `μ = ν`, `c = 1` and `j(v) = g v (y, 1)`, gives `Ψ(y) = ∫ 𝔨(ξ) Ψ(y ξ) dξ`. {lean lines 243-248}
3. The pairings at each place give `A_wᴴ diag(s) A_w = 0`, so it suffices that `Ψ(z ξ) = Ψ(ξ)` for every `z` as in the dilation line; then the cusp kernel makes the integral of step 2 zero. {lean lines 249-251}
4. For such `z`, `u = (z, 1)` lies in `𝒰`. As `v ↦ F(g v (ξ, 1))` is continuous and invariant under `Γ ∩ 𝒰`, and the Haar measure of `𝒰` is right invariant (step 1), right translation by `u` keeps its integral; as `(z, 1)(ξ, 1) = (z ξ, 1)`, that is `Ψ(z ξ) = Ψ(ξ)`. {lean lines 252-261}

## About this proof
The mean of `F(g v y)` over `v` in `(Γ ∩ 𝒰) \ 𝒰`, as a function of the real point `y`, is again fixed by the cusp kernel, and it is invariant under the real points `z` whose components dilate by `1` along each `A_w`. A cusp kernel annihilates every bounded continuous function with that invariance (a case of Harish-Chandra's theorem that the K-finite coefficients of a discrete series have vanishing constant terms). So the mean is zero. Finite covolume gives the right invariance of step 4, and makes constants integrable against `ν`, which the continuity of the mean, its bound `C ν(𝒰)` and the exchange of integrals in step 2 all need. Its users are a bound by the oscillation and cuspidality of forms.

## Not opened
- The proofs of the cusp kernel lemma, the unimodularity lemma, the closedness of `𝒰`, the discreteness of `Γ` in `G`, Fubini for right convolution and right translation in the quotient.
- The definitions of cusp kernels, the quotient measure and its cutoff, the space `W` and its rational points, beyond the words above.
