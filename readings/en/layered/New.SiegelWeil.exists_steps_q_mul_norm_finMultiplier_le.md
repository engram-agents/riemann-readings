## What this proof uses
- Standing assumptions: a CM field `E` with a CM type and Weil data; a finite index set `n`; a set `A` of finite places; `G_f` the finite adelic unitary group (`g` in `GL_n(𝔸_f)` with `gᴴ g = 1`), and `localLevel n A` its points whose component at each place of `A` is integral with integral inverse. {lean New.SiegelWeil.exists_steps_q_mul_norm_finMultiplier_le} {lean New.Gf} {lean New.localLevel}
- Support: `g ∈ G_f` is supported on `A` and its conjugate if its component is `1` at every place `w` with neither `w` nor its conjugate in `A`; `A ∪ Ā` is the set of the places of `A` and their conjugates. {lean New.Gf.supportedOn} {lean New.Gf.mem_supportedOn} {lean Set.conjClosure} {lean New.Gf.atPlace}
- The multiplier: `|Δ_f(g)|²`, for the finite multiplier `Δ_f(g)` of `g ∈ G_f`, is the index of `Ô^n ∩ g⁻¹ Ô^n` in the standard lattice `Ô^n`, `Ô` the integral finite adeles. {lean New.finMultiplier} {lean New.norm_glMultiplier_sq} {lean New.stdLattice}
- Coset representatives: each coset `γ` of `localLevel n A` has a chosen representative `g_γ`, supported on `A` and its conjugate; the representative of the coset of a point `u` so supported has the multiplier of `u`. {lean New.SiegelWeil.cosetRep} {lean New.SiegelWeil.mk_cosetRep} {lean New.SiegelWeil.finMultiplier_cosetRep_mk}
- The stabiliser: the stabiliser `K₀` of `Ô^n` in `G_f` lies in `localLevel n A`. {lean New.stdLevel} {lean New.stdLevel_le_localLevel}
- Steps: a step at `w` is a line in the `n`-space over the residue field at `w` with a neighbour class, the residue of a uniformizer times a finite adele supported at `w` with a pole of order at most `1` and integral trace; `q_w > 1` is the order of the residue field. {lean New.SiegelWeil.NeighbourStep} {lean New.FinPlace.q}
- Neighbour vectors: `ν` is a neighbour vector at `w` if it is supported at `w`, has poles of order at most `1` there and some pole, and has integral norm `ν* ν`; then `ρ ∈ G_f` maps its neighbour into `Ô^n` if `ρ ν ∈ Ô^n` and `ρ z ∈ Ô^n` for every `z ∈ Ô^n` with `ν* z` integral. {lean New.SiegelWeil.IsNeighbourVector} {lean New.SiegelWeil.MapsNeighbour}
- A family of steps (`exists_family_mapsNeighbour`): at each finite place `w` there are elements of `G_f` supported on `w` and its conjugate, one for each step at `w`, such that for every neighbour vector at `w` one of them maps its neighbour into `Ô^n`. {lean New.SiegelWeil.exists_family_mapsNeighbour}
- A neighbour vector (`exists_isNeighbourVector_mulVec`): if `g ∈ G_f` is not in `K₀`, then at some place `w` where `g` has a component other than `1`, `g z` is a neighbour vector at `w` for some `z ∈ Ô^n`. {lean New.SiegelWeil.exists_isNeighbourVector_mulVec}
- One step lowers the index (`q_mul_norm_finMultiplier_mul_sq_le`): if `z ∈ Ô^n`, `g z` is a neighbour vector at `w` and `ρ` maps its neighbour into `Ô^n`, then `q_w |Δ_f(ρ g)|² ≤ |Δ_f(g)|²`. {lean New.SiegelWeil.q_mul_norm_finMultiplier_mul_sq_le}
- The conclusion: there are points `ρ_σ ∈ G_f`, one for each step `σ` at a place `w` of `A` or its conjugate, such that every coset `γ ≠ 1` has a step `σ`, at some place `w` of `A` or its conjugate, with `q_w |Δ_f(g_{ρ_σ γ})|² ≤ |Δ_f(g_γ)|²`. {lean New.SiegelWeil.exists_steps_q_mul_norm_finMultiplier_le}

## Proof
1. At each place `w` choose a family of steps, and let `ρ_σ` be its member for the step `σ` at `w`. {lean lines 575-580}
2. Let `γ ≠ 1` be a coset. Its representative `g_γ` is not in `K₀`: otherwise it would lie in `localLevel n A`, and `γ` would be trivial. {lean lines 581-584}
3. So at some place `w` where `g_γ` has a component other than `1`, `g_γ z` is a neighbour vector for some `z ∈ Ô^n`, and some step `σ` at `w` has `ρ_σ` mapping its neighbour into `Ô^n`. {lean lines 585-589}
4. As `g_γ` is supported on `A` and its conjugate, `w` lies in `A ∪ Ā`; and as `ρ_σ` is supported on `w` and its conjugate, it too is supported on `A` and its conjugate. {lean lines 590-598}
5. So the representative of `ρ_σ γ` has the multiplier of `ρ_σ g_γ`, and as one step lowers the index, `q_w |Δ_f(ρ_σ g_γ)|² ≤ |Δ_f(g_γ)|²`. {lean lines 599-604}

## About this proof
This is one step of the walk through neighbours. A coset other than `1` has a representative that moves the standard lattice `Ô^n`, and so its image of `Ô^n` holds a neighbour vector at some place `w` where it is not `1`, a place of `A` or its conjugate. One of finitely many fixed points `ρ_σ` at `w`, chosen in advance for each step, moves that neighbour back into `Ô^n`, and the index `|Δ_f|²` drops by the factor `q_w` at least. Its user is the bound on the sum of the vacuum coefficients (`tsum_ofReal_norm_vacuumCoeff_le`), which descends along these steps.

## Not opened
- The proofs of the family of steps, of the neighbour vector and of one step lowering the index.
- The definitions of the multiplier `Δ_f`, of the stabiliser `K₀`, of neighbour classes and of the chosen representatives, beyond the words above.
