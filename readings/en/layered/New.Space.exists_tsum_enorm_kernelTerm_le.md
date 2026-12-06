## What this proof uses
- Standing assumptions: a CM field `E`; a hermitian space `V` over `E` with a point, of rank `n` and matrix `J`, with adelic unitary group `G = G_∞ × G_f`, into which the point of `V` embeds the rational unitary group `U(J)`, and we write `γ` also for its image in `G`; a test function `φ` on `G_f`; a function `𝔨` on `G_∞` and naturals `B`, `j` with `8n² + 1 + j ≤ B`. {lean New.Space.exists_tsum_enorm_kernelTerm_le} {lean New.Space} {lean New.G} {lean New.Space.ratEmbed} {lean New.TestFunction}
- Decay of `𝔨`: a real `C` with `|𝔨(h)| ‖h‖^B ≤ C` for all `h ∈ G_∞`, where `‖h‖` is the product over the infinite places of the operator norms of `h`. {lean New.Space.exists_tsum_enorm_kernelTerm_le}
- Majorant: for `y ∈ G`, `μ_A(y) = |φ(y_f)| / ‖y_∞‖^A`, the majorant of exponent `A`. {lean New.Space.majorant}
- Kernel terms: for a set `Z ⊆ U(J)` and `g, z ∈ G`, the term of `γ` is `1_Z(γ) 𝔨(y_∞) φ(y_f)` with `y = g⁻¹γz`. {lean New.Space.kernelTerm} {lean New.U}
- Height: `ht(z) = 1/λ`, for `λ` the first minimum, cut off at `1`, of `V` with its point moved by `z`. {lean New.Space.height} {lean New.Space.move} {lean New.Space.firstMinimum}
- Decay against the majorant (`norm_mul_le_majorant`): for every `y ∈ G`, `|𝔨(y_∞) φ(y_f)| ≤ C μ_B(y)`. {lean New.Space.norm_mul_le_majorant}
- Gain from size at infinity (`majorant_le_pow_mul`): for real `ρ`, if `A + j ≤ B` and `1 ≤ ρ ‖y_∞‖` unless `φ(y_f) = 0`, then `μ_B(y) ≤ ρ^j μ_A(y)`. {lean New.Space.majorant_le_pow_mul}
- Crude bound (`exists_tsum_majorant_le`): there is `D ≥ 0` with, for all `g, z ∈ G`, the sum over `γ ∈ U(J)` of `μ_{8n²+1}(g⁻¹γz)` at most `D ht(z)^δ`, where `δ = 4 ℓ n²` and `ℓ` is the number of infinite places of `E`. {lean New.Space.exists_tsum_majorant_le} {lean New.Core.numInfPlaces}

## Proof
1. `C ≥ 0`, as the left side of the decay bound at `h = 1` is at least `0`. The crude bound gives `D ≥ 0`; let `δ = 4 ℓ n²`. {lean lines 230-233}
2. Take the constant `C D ≥ 0`, and fix `Z`, `g`, `z` and `ρ ≥ 0` with `1 ≤ ρ ‖(g⁻¹γz)_∞‖` for every `γ ∈ Z` with `φ((g⁻¹γz)_f) ≠ 0`. {lean lines 234-234}
3. For `γ ∈ Z` and `y = g⁻¹γz`, the term of `γ` has modulus at most `C μ_B(y)` by decay, so at most `C ρ^j μ_{8n²+1}(y)` by the gain, as `(8n² + 1) + j ≤ B` and `C ≥ 0`. For `γ ∉ Z` the term is `0`, at most `C ρ^j μ_{8n²+1}(y)` as `C`, `ρ` and `μ` are `≥ 0`. {lean lines 235-244}
4. Summing over `γ ∈ U(J)` in `[0, ∞]`, where `C ρ^j ≥ 0` comes out of the sum, the sum of the moduli of the terms is at most `C ρ^j` times the sum of `μ_{8n²+1}(g⁻¹γz)`, so at most `C D ρ^j ht(z)^δ` by the crude bound. {lean lines 245-254}

## About this proof
This bounds the sum over `γ ∈ U(J)` of the moduli of the kernel terms, with a gain from points that are large at infinity: when `ρ ‖(g⁻¹γz)_∞‖ ≥ 1` for every `γ ∈ Z` with `φ((g⁻¹γz)_f) ≠ 0`, the decay of `𝔨` beyond the `8n² + 1` powers that the crude bound needs buys a factor `ρ^j`. Its users are the bound by a power of the height, which takes `j = 0` and `ρ = 1` as `‖y_∞‖ ≥ 1`, and the bound when every `γ ∈ Z` lies outside the stabilizer of a cusp frame's isotropic span, which takes `B ≥ 13 n³`.

## Not opened
- The proofs of the decay against the majorant, the gain from size at infinity and the crude bound.
- The definitions of test functions, of the embedding of `U(J)` in `G` and of the first minimum, beyond the words above.
