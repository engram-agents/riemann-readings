## What this proof uses
- Standing assumptions (1.3.253): admissible data `D` with `f` infinite places `τ`, rank `r`, `m` lifts, `t = 5r`, `k = r + 1 − m` and size parameters `x`, `a`, `b`; `K` is the imaginary quadratic field of the parameters. {lean New.Data.heightLe_norm_trivialLift_sq} {lean New.Parameters.K}
- A main pair `p = (ν, z)` for `j` (5.1.9): `1 ≤ j ≤ m`, the index type has `2z` elements and `2 ≤ z`, `m < z ≤ r`, the tame part of `ν` is `ω^j` for the fixed residue characters `ω`, and `w_j + r − t ≤ c ≤ w_j` at every infinite place, for `ν` of weight `−c` and `w_j` the weight of the character of the `j`-th lift. {lean New.Data.CriticalPair.IsMainPair}
- The untwisted lift: `φ_p` is the normalised theta lift of `ν` to the definite `U(2z)`, without twist. {lean New.Data.CriticalPair.trivialLift} {lean New.Data.TameChar.one}
- Heights (1.2.17): `y` has height at most `c′` if some `H ≠ 0`, `α` and `h_ℓ ≥ 0` have `|σ H| ≤ exp α` for every automorphism `σ` of `ℂ`, `|ι(H y_ι)| ≤ ℓ^(h_ℓ)` for every `ι`, and `α + Σ h_ℓ log ℓ ≤ c′` over every finite set of primes. {lean New.HeightLe}
- Heights from a multiplier (1.2.21): if `H ≠ 0` has `|σ H| ≤ exp α` and `|ι(H y_ι)| ≤ exp u_ℓ` (reals `u_ℓ` of any sign), with `α + Σ u_ℓ ≤ c′` over every finite set of primes, then `y` has height at most `c′`. {lean New.HeightLe.of_mul_le}
- The constants (5.1.11, 1.3.86): `denominatorBudget = f a log³ b / (m k)`, and `jetSize i = log i! + i log(M/Ω)`, the size of a derivative of order `i`, with `M` the product of the two level primes and `Ω` the real number of 1.3.22; `κ` is the weight of `D`. {lean New.Data.denominatorBudget} {lean New.Data.jetSize}
- Empty rows (6.4.36): a critical pair `q = (ν′, z′)` has an empty row on `n` when `n` has `2z′` elements, `2 ≤ z′`, and `ν′` has weight `−z′` at every infinite place. {lean New.Data.CriticalPair.HasEmptyRow}
- A pair with an empty row (6.4.117): for `card n` even with `4 ≤ card n ≤ t`, and a character `μ` of weight zero whose tame part is trivial off the chosen places, some critical pair has an empty row on `n`, that tame part, and character `μ` after the twist by `υ^(card n / 2)`. {lean New.Data.exists_hasEmptyRow}
- Conjugates of `‖φ‖²` (6.4.116): for `σ` over `K` and an index set with at least `4` elements, there is a constant `C_σ` such that every critical pair `p = (ν, z)` with `2z` indices in that set has a real `s_p ≥ −4f`, with `s_p ≤ 4f` if the row is empty, and `log|σ ‖φ_p‖²| = C_σ + s_p + Σ_τ jetSize(c(τ) − z)`. {lean New.Data.CriticalPair.exists_log_norm_map_norm_sq_trivialLift_eq_add_sum_jetSize}
- Row lengths of a main pair (6.4.119): at every `τ` the row length `c(τ) − z` lies between `κ(τ)` and `κ(τ) + x⁴²`. {lean New.Data.CriticalPair.IsMainPair.negWeight_sub_z_mem_Icc}
- Jet sizes grow (3.5.80): `jetSize i ≤ jetSize i′` whenever `i ≤ i′`. {lean New.Data.jetSize_le_add}
- The integral algebraic part (6.4.42, 3.2.300, 6.4.38, 5.1.4): for the trivial twist, which has the trivial character and empty modulus, it is `#GL(rt) B_q² ‖φ_q‖²`, with `#GL(rt)` the order of the chosen group and `B_q` the denominator bound of `q`, both whole numbers. {lean New.Data.CriticalPair.integralAlgebraicPart} {lean New.Data.toAutChar_one_and_toTwist_one_and_Q_one} {lean New.Data.chosenGroupOrder} {lean New.Data.CriticalPair.denomBound}
- Its size and integrality (6.4.110, 6.4.100): `#GL(rt) B_q² ≤ exp(x³³)` when `q` has an empty row, and the integral algebraic part has norm at most `1` under every `ι : ℂ ≅ ℚ̄_ℓ`. {lean New.Data.CriticalPair.chosenGroupOrder_mul_denomBound_sq_le} {lean New.Data.CriticalPair.norm_integralAlgebraicPart_one_le_one}
- Automorphisms (2.4.74): every automorphism of `ℂ` has the same absolute values as some automorphism over `K`. {lean New.Parameters.exists_algEquiv_norm_eq}
- Bounds of the data (1.3.142): `x³³ + 8f ≤ denominatorBudget`. {lean New.Data.le_of_hasLogBound}

## Proof
1. As `p` is a main pair, `2 ≤ z ≤ r`, so `4 ≤ 2z ≤ t`; take a critical pair `q = (υ^(−z), z)` with an empty row on the same `2z` indices. Let `H = #GL(rt) B_q² ‖φ_q‖² / ‖φ_p‖²`. {lean lines 472-485}
2. Fix `σ` over `K`. By the conjugates of `‖φ‖²`, `log|σ ‖φ_q‖²| = C_σ + s_q` with `s_q ≤ 4f`, since the rows of `q` are empty and `jetSize 0 = 0`, and `log|σ ‖φ_p‖²| = C_σ + s_p + Σ_τ jetSize(c(τ) − z)` with `s_p ≥ −4f` and that sum at least `Σ_τ jetSize κ(τ)`. {lean lines 486-499}
3. So `C_σ` cancels in `log|σ H|`, and `#GL(rt) B_q² ≤ exp(x³³)` gives `log|σ H| ≤ x³³ + 8f − Σ_τ jetSize κ(τ)`, at most `denominatorBudget − Σ_τ jetSize κ(τ)`. {lean lines 500-510}
4. Apply heights from a multiplier with `H` and every `u_ℓ = 0`: each automorphism of `ℂ` has the absolute values of one over `K`, and `H ‖φ_p‖²` is the integral algebraic part of `q`, of norm at most `1` under every `ι`. {lean lines 511-521}

## About this proof
The conjugates of `‖φ_p‖²` are known only up to a constant `C_σ` that depends on `σ` and the number of indices but not on the pair. Dividing into the same quantity for a pair `q` of the same rank with an empty row cancels that constant, and `q`'s integral algebraic part makes the quotient times `‖φ_p‖²` integral, so nothing is spent at the primes. The whole budget is spent at infinity: `q` costs at most `x³³ + 8f`, and the jet sizes of `p`'s rows, at least those of the weights `κ(τ)`, are subtracted. Its user is the height of the inverse ratios (`heightLe_inv_ratio`).

## Not opened
- The proofs of the cited lemmas: the conjugates of `‖φ‖²`, the pair with an empty row, the row lengths, jet-size growth, the size and integrality of the integral algebraic part, the automorphisms and the bounds of the data.
- The definitions of the theta lift, the chosen group and the denominator bound, beyond the words above.
