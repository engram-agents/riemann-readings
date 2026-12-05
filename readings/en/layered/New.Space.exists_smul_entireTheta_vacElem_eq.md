## What this proof uses
- Standing assumptions: a CM field `E` with infinite places `Φ`; a finite index set `n`; a standard space `V` over `E` of rank `n` (all signs `+1`, the point the identity); `δ ∈ E` integral at the finite places, with `δ δ̄ = Q` a nonzero natural. {lean New.Space.exists_smul_entireTheta_vacElem_eq} {lean New.Space.IsStd}
- The lattice `𝔞₀ⁿ`: the vectors `γ` of `Eⁿ` whose finite image `α⁻¹ γ` lies in `Ôⁿ`, `α` the finite idele of the fixed Weil data. {lean New.idealLattice} {lean New.finiteImage} {lean New.stdLattice}
- Representatives: `y_i` represent `δ⁻¹ 𝔞₀ⁿ` modulo `𝔞₀ⁿ` if each lies in `δ⁻¹ 𝔞₀ⁿ` and every element of `δ⁻¹ 𝔞₀ⁿ` is congruent modulo `𝔞₀ⁿ` to exactly one of them (so there are finitely many); likewise `γ_j` for `𝔞₀ⁿ` modulo `δ̄ 𝔞₀ⁿ`. {lean New.IsRepresentativeSystem}
- Translations of functions on `ℂ^(Φ × n)`: `T_γ` is the translation by the real image of `γ`, twisted by the exponential factor of the standard hermitian form; `S_γ` is `T_γ` times the semicharacter at the finite image of `γ`; `T_γ` and `T_γ′` commute up to `ψ(γ, γ′) = exp(2πi {γ, γ′})`, `{·,·}` the Riemann form. {lean New.ratShift} {lean New.signedShift} {lean New.ratPhase} {lean New.stdLattice.semichar}
- Theta functions: `F` is a theta function for a subgroup `L` of `Eⁿ` if it is entire and `S_γ F = F` for every `γ ∈ L`; `ϑ` is the theta function of the vacuum of `V`. {lean New.IsThetaFunction} {lean New.Space.entireTheta} {lean New.Space.vacElem}
- The dual lattice (`mem_star_smul_idealLattice_iff`): for `δ ≠ 0`, `γ` lies in `δ̄ 𝔞₀ⁿ` exactly when `ψ(γ, y) = 1` for every `y ∈ δ⁻¹ 𝔞₀ⁿ`. {lean New.mem_star_smul_idealLattice_iff}
- Translates and averages: if `F` is a theta function for `L` and `ψ(γ, y) = 1` for all `γ ∈ L`, then `T_y F` is one too; and if the `γ_j` represent `𝔞₀ⁿ` modulo `L`, then `Σ_j S_(−γ_j) F` is a theta function for `𝔞₀ⁿ`. {lean New.IsThetaFunction.ratShift} {lean New.IsThetaFunction.sum_signedShift}
- One theta function for `𝔞₀ⁿ` (`isThetaFunction_iff`): in a standard space, the theta functions for `𝔞₀ⁿ` are exactly the multiples `c ϑ` of the vacuum's. {lean New.Space.isThetaFunction_iff}
- Orthogonality (`sum_ratShift_sum_signedShift`): for `δ ≠ 0` and `F` a theta function for `δ̄ 𝔞₀ⁿ`, `Σ_i T_(−y_i) Σ_j S_(−γ_j) T_(y_i) F` is `F` times the number of the `y_i`; its proof sums the phases `ψ(−γ_j, y_i)` over the `y_i`. {lean New.IsThetaFunction.sum_ratShift_sum_signedShift} {lean New.sum_ratPhase_inv_smul}
- The count (`card_representatives_idealLattice`): there are `Q^(|Φ| |n|)` of the `y_i`, and `Q^(|Φ| |n|)` of the `γ_j`. {lean New.card_representatives_idealLattice}

## Proof
1. `δ ≠ 0`, as `δ δ̄ = Q ≠ 0`. Fix `i`: every `γ ∈ δ̄ 𝔞₀ⁿ` has `ψ(γ, y_i) = 1` by the dual lattice. {lean lines 355-359}
2. So `T_(y_i) F` is a theta function for `δ̄ 𝔞₀ⁿ`, and `Σ_j S_(−γ_j) T_(y_i) F` one for `𝔞₀ⁿ`; by the one theta function for `𝔞₀ⁿ`, that sum is `c_i ϑ` for some `c_i ∈ ℂ`. {lean lines 360-362}
3. Then `Σ_i c_i T_(−y_i) ϑ = Σ_i T_(−y_i) Σ_j S_(−γ_j) T_(y_i) F`, which is `F` times the number of the `y_i` by orthogonality, and that number is `Q^(|Φ| |n|)`. {lean lines 363-367}

## About this proof
This is Fourier inversion on the finite group `δ⁻¹ 𝔞₀ⁿ / 𝔞₀ⁿ`. Averaging a translate `T_(y_i) F` over the signed translations by `𝔞₀ⁿ / δ̄ 𝔞₀ⁿ` gives a theta function for the larger lattice `𝔞₀ⁿ`, which is a multiple of the vacuum's; summing the translates back, the commutator phases are characters of the finite group, and their orthogonality leaves only `F`. So `F` is a combination of translates of `ϑ`. The file cites this as known, after Mumford's Tata lectures on theta I: theta functions for a sublattice are spanned by translates of the theta function of a principal polarization. Its users are `fourier_inversion`, which reads both equations back on vectors of `𝒮 V`, and `exists_entireTheta_eq_of_isThetaFunction`, which concludes that `F` is the theta function of a vector of the finite part of `𝒮 V`.

## Not opened
- The proofs of the dual lattice, of translates and averages, of the one theta function for `𝔞₀ⁿ`, of orthogonality and of the count.
- The definitions of the translations, the semicharacter, the Riemann form, the vacuum and its theta function, beyond the words above.
