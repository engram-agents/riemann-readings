## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; a prime `N`; a finite set `P` of places of `E` that holds one place of each conjugate pair above `N`, each with residue field of `N` elements and `N` as a uniformiser; `E_P` the product of the completions at `P`, `𝒪_P` its integers. {lean New.IsSplitLevel} {lean New.CMType} {lean New.WeilData} {lean New.FinPlace} {lean New.LocProd}
- A chain: for each `j ≥ 0` a finite index set `X_j`, a complex representation `π_j` of `GL_{X_j ⊔ ∗}(E_P)`, and lifts `L_j(Ψ) : π_j → π_{j+1}`, linear in the datum `Ψ`, a function on matrices over `E_P` with rows `X_{j+1} ⊔ ∗` and columns `X_j ⊔ ∗`. {lean New.IsSplitLevel.compUpTo_gluedLift_eq_smul}
- The data: on integral matrices, `directDatum` is the indicator of last column `≡` the last basis vector mod `N`; `lastColDatum y` the indicator of last column `≡ y`; `charDatum y` is `ψ_N` of the last row paired with `y`, where `ψ_N(y) = ψ(−y/N)` for the standard additive character `ψ`. {lean New.IsSplitLevel.directDatum} {lean New.IsSplitLevel.lastColDatum} {lean New.IsSplitLevel.charDatum} {lean New.IsSplitLevel.psiN}
- The lift law with factor `γ`: integral invertible matrices move between the datum and the two representations with no factor, and `D = diag(1, …, 1, N⁻¹)` gives `π′(D) L(lastRowDatum) = γ L(directDatum) π(D)`, `lastRowDatum` the indicator of last row `≡` the last basis vector. {lean New.IsSplitLevel.LiftLaw} {lean New.IsSplitLevel.diagNInv} {lean New.IsSplitLevel.lastRowDatum}
- The hypotheses: each `L_j` obeys the lift law with factor `γ_j`; `d_0, d_1, …` are complex numbers; `φ ∈ π_0` is ramified; `p ≥ 0`. {lean New.IsSplitLevel.compUpTo_gluedLift_eq_smul}
- Ramified vectors: `φ` is ramified if at each `w ∈ P` it is `ψ′ − ϑ ψ′` (`ϑ ψ′` is `π` of the scalar matrix `ϑ` applied to `ψ′`) for some vector `ψ′` and an integral unit scalar `ϑ` that is `1` modulo `N` at the other places of `P`. {lean New.IsSplitLevel.ramified}
- The operator `Up`: `π(D)` times the sum over the vectors `y` mod `N` with unit last entry of `ψ_N(y_last)` times `π` of an integral matrix taking the last basis vector to `y` mod `N`. {lean New.IsSplitLevel.upOperator}
- Glued double lifts and composites: `G_i = d_i π_{2i+2}(D) ∑_y L_{2i+1}(charDatum y) L_{2i}(lastColDatum y)`, over all vectors `y` mod `N` indexed by `X_{2i+1} ⊔ ∗`; the composite of the first `j` maps of a sequence is the `(j−1)`-th after … after the `0`-th. {lean New.IsSplitLevel.gluedLift} {lean New.compUpTo}
- Primitive vectors: `κ_i` is the number of vectors mod `N` indexed by `X_{2i+1} ⊔ ∗` that at every place of `P` have some unit entry. {lean New.IsSplitLevel.primitiveVectors}
- The conclusion: the composite of `G_0, …, G_{p−1}` takes `φ` to `∏_{i<p} (d_i κ_i ∏_{l<2i+2} γ_l)` times the composite of the first `2p` direct lifts `L_l(directDatum)` applied to `Up^p φ`. {lean New.IsSplitLevel.compUpTo_gluedLift_eq_smul}
- Ramified vectors stay ramified under `Up` and its powers, and under the composites of direct lifts. {lean New.IsSplitLevel.upOperator_pow_mem_ramified} {lean New.IsSplitLevel.compUpTo_direct_mem_ramified}
- `Up` through direct lifts: on ramified `φ`, `Up` of the composite of the first `j` direct lifts of `φ` is `∏_{l<j} γ_l` times that composite of `Up φ`. {lean New.IsSplitLevel.upOperator_compUpTo_direct}
- One glued double lift: for lifts `L`, `L′` obeying the lift law with factors `γ`, `γ′` and ramified `φ`, `π″(D) ∑_y L′(charDatum y) L(lastColDatum y) φ` is `κ γ′ γ` times the two direct lifts of `Up φ`, `κ` the number of primitive vectors. {lean New.IsSplitLevel.LiftLaw.glued_eq_direct_direct_upOperator}

## Proof
1. By induction on `p`; for `p = 0` both sides are `φ`, as the empty composite is the identity and the empty product is `1`. {lean lines 901-902}
2. From `p` to `p + 1`: let `V_j` be the composite of the first `j` direct lifts of `Up^p φ`; it is ramified, as `Up^p φ` is. {lean lines 903-907}
3. By `Up` through direct lifts, `Up V_{2p}` is `∏_{l<2p} γ_l` times the first `2p` direct lifts of `Up^{p+1} φ`. {lean lines 908-912}
4. By one glued double lift and step 3, `G_p V_{2p}` is `d_p κ_p ∏_{l<2p+2} γ_l` times the first `2p + 2` direct lifts of `Up^{p+1} φ`. {lean lines 913-929}
5. By induction the first `p` glued lifts take `φ` to the scalar for `p` times `V_{2p}`, and `G_p` is linear, so step 4 gives the claim for `p + 1`. {lean lines 930-930}

## About this proof
Each glued double lift turns into two direct lifts after one `Up`, at the cost of `d_i`, the count `κ_i` and the two factors of its lifts. The induction then moves each new `Up` back through all the earlier direct lifts to the source, and that move costs the product of their factors. So after `p` glued lifts all `p` copies of `Up` sit at the source, and the scalar collects `d_i κ_i ∏_{l<2i+2} γ_l` for each `i`. The work is in one glued double lift and in moving `Up` through the direct lifts, both proved before this lemma.

## Not opened
- The proofs of one glued double lift, of `Up` through direct lifts, and of the facts on ramified vectors.
- The definitions of the representations, the additive character `ψ`, the integral matrix behind `Up` and the reduction modulo `N`, beyond the words above.
