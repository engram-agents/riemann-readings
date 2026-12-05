## What this proof uses
- Standing assumptions: admissible data `D` with CM field `E`; a descent pair `O` over `E`: the hermitian space `W` and the standard space `V`, of dimensions `|W| < |V|`, a character `μ` of `U(1)` of weight `e` and tame part `ψ`, and chosen places `w_i`; `t′ = |V| − |W|`; a prime `ℓ` with `ι : ℂ ≅ ℚ̄_ℓ`. {lean New.Selmer.IsRepOfType.isMainSummandLike_twistByChar} {lean New.DescentPair.rankDiff}
- Lift setting: among other conditions, `|W|` and `t′` are odd, and `ψ = ω^j ψ_ϑ` for some `1 ≤ j ≤ m`, with `ψ_ϑ` the tame part of the twist `ϑ`; here `ϑ` is trivial. {lean New.Selmer.IsLiftSetting}
- Residue characters: `ω_w` is a character of the residue field at `w`, trivial unless `w` is chosen. {lean New.Data.chiMLocal}
- Type: `R` of rank `|W|` is of type `(q, J, c, S)` if it is conjugate self-dual of twist `1 − q`, has jumps `J` and level `S`, and inertia at each `w_i` acts through the roots of `c_i`; here `q = |W|` and `S` is empty. {lean New.Selmer.IsRepOfType}
- Weight conditions for a rank `s`, a string length `q` and jumps `J`: `1 ≤ s ≤ r_D` and `q ≤ t_D`; for one `j′ ≤ m`, each jump lies in a fixed band away from `0` or within `t_D` of `∓` a lift weight; few jumps are small; at most `s` jumps at `σ` and `σ̄` together are negative. {lean New.Selmer.IsMainSummandWeights}
- Like a main summand, for `R` of rank `s`, jumps `J`, string length `q`: conjugate self-dual of twist `1 − q`, empty level, the weight conditions, and four more: above `p₀ p₁` and prime to `ℓ`, a power prime to the place kills inertia and two determinants have bounded valuation; a lattice's image spans all matrices and holds a scalar of given cyclotomic character; an inertia element acts by a scalar of large order. {lean New.Selmer.IsMainSummandLike}
- Inverses: if `μ` has weight `e` and tame part `ψ`, then `μ⁻¹` has weight `−e` and tame part `ψ⁻¹`. {lean New.AutChar.HasWeight.inv}
- Algebraic characters: for `ν` of weight `η`, the algebraic Hecke character `ν(z / z̄) υ(z)^(−p) |z|^(h′ − p/2)` has infinity type `h′ + η(v) − p` at the embedding the CM type chooses at `v`, and `h′ − η(v)` at the other. {lean New.AutChar.HasWeight.toAlgebraic}
- Signs: `ε_σ` is `1` if `σ` is the embedding the CM type chooses at its place, and `−1` otherwise. {lean New.Selmer.cmSign}
- Twisting by an avatar (`twist_avatar`): under a lift setting, let `R` be of type `(q, J, c, S)`, and `ν` of weight `η` with tame part `φ` trivial off the chosen places. With `(q′ − 1) + (2h′ − p) = q − 1`, `q′ − 1` and `q − 1` truncated, `R` twisted by the avatar of the character above is of type `(q′, J′, c′, S)`, `J′` the jumps minus its infinity type. {lean New.Selmer.IsRepOfType.twist_avatar} {lean New.twistByChar}
- Scaled labels: in `twist_avatar`, `c′_i` is `c_i` with its roots multiplied by the element of the residue field that names `φ(w_i)`; for `φ = ψ⁻¹` these are the scaled type polynomials of `O` and `c`. {lean New.Selmer.scaledTypePoly}
- From a type to a main summand (`IsRepOfType.isMainSummandLike`): under the lift setting, if `R` of rank `s` is of type `(q, J, c′, ∅)` with the scaled type polynomials, and `s`, `q` and `J` meet the weight conditions, then `R` is like a main summand with string length `q`. {lean New.Selmer.IsRepOfType.isMainSummandLike}
- The conclusion (7.2.119): for a lift setting with the trivial twist and `h ∈ ℤ` with `|W| − t′ = 2h`, if `R` is of type `(|W|, J, c, ∅)` and the jumps `u − (h − ε_σ e(v))`, `v` the place of `σ`, meet the weight conditions for `|W|` and `t′`, then `R` twisted by `θ`, the avatar of `μ⁻¹(z / z̄) |z|^h`, is like a main summand with these jumps and string length `t′`. {lean New.Selmer.IsRepOfType.isMainSummandLike_twistByChar}

## Proof
1. By the lift setting with the trivial twist, `ψ = ω^j`, so `ψ⁻¹` is `1` off the chosen places. {lean lines 277-281}
2. As `t′` is odd, `t′ ≥ 1`, so with `|W| − t′ = 2h` the truncated `(t′ − 1) + (2h − 0) = |W| − 1` holds. The infinity type of `μ⁻¹(z / z̄) |z|^h` at `σ` is `h − ε_σ e(v)`. {lean lines 283-288}
3. Twisting by `θ`, with weight `−e`, tame part `ψ⁻¹`, `p = 0` and `h′ = h`, gives a twist of type `(t′, J′, c′, ∅)`, `J′` the lowered jumps and `c′` the scaled type polynomials. {lean lines 289-292}
4. As the lowered jumps meet the weight conditions for rank `|W|` and string length `t′`, the twist is like a main summand. {lean lines 293-293}

## About this proof
This lemma (7.2.119) turns a representation of a type into one like a main summand, after a twist. Twisting by `θ` moves the twist from `1 − |W|` to `1 − t′` and lowers each jump by `h − ε_σ e(v)`. It multiplies the roots of each label by the element naming `ψ(w_i)⁻¹`, so the labels become the scaled type polynomials. The lift setting makes `ψ` trivial off the chosen places, as `twist_avatar` requires. The hypothesis is that the lowered jumps meet the weight conditions. Its user, the main summand for `O` (`New.Selmer.exists_isMainSummand_of_isRepOfType`, 7.2.122), takes the twist `θ R` as its main summand.

## Not opened
- The proofs of `twist_avatar`, of `IsRepOfType.isMainSummandLike` and of the infinity type.
- The definitions of descent pairs, lift settings, types, jumps, avatars and the four conditions of a main summand, beyond the words above.
