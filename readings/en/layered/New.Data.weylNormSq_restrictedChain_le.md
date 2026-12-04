## What this proof uses
- Standing assumptions: admissible data `D` with CM field `E`, scales `x`, `b` and `a = x b`, level `N`, `m` lifts from `X_0` to `X_m` and restriction to `Y_m`, and `f` infinite places; a weak chain datum `Ψ` for the trivial twist, with translations `ν`; an automorphism `σ` of `ℂ`; a source form `φ` with `weylNormSq(σ φ(g)) ≤ exp B` at every `g`. {lean New.Data.weylNormSq_restrictedChain_le} {lean New.Data.IsWeakChainDatum} {lean New.Data.restrictedChain} {lean New.weylNormSq}
- The exponent: `h_main` (`mainAmount`), `rem` (`totalRemainder`), `gain_p` for the primes `p < x₁` not split in `ℚ(√−d)`, and `errorUnit = f a log³ b`. {lean New.Data.mainAmount} {lean New.Data.totalRemainder} {lean New.Data.gain} {lean New.Data.smallNonsplitPrimes} {lean New.Data.errorUnit}
- Size of a coefficient sum: `∑_ν |σ(Ψ(ν))| ≤ exp(x^60)`, one of the conditions on a weak chain datum. {lean New.Data.IsWeakChainDatum}
- A chain of lifts is a plain sum (3.4.76): the value of the chain combination at a point `g` is the sum, over tuples `c` of classes for the levels `levelX j`, `j < m`, and over `ν` in the support of `Ψ`, of `Ψ(ν)` times the product of the `m` kernels at the points `classPoints c g`, applied to `φ`. {lean New.Data.chainCombination_eq_sum} {lean New.kernelProduct} {lean New.classPoints}
- One kernel (3.5.95): for `j < m`, the kernel of lift `j` with the translate by `ν` multiplies `√weylNormSq` of `σ`-conjugates by at most `exp(x^50 + rowSizeSum(j)/2)`. {lean New.Data.sqrt_weylNormSq_jetMap_le} {lean New.Data.rowSizeSum}
- A product of kernels (3.2.291): if each kernel multiplies a size by at most `r_j ≥ 0` and the values of `φ` have size at most `B′`, the product of the first `m` kernels has size at most `(∏_j r_j) B′`. {lean New.apply_kernelProduct_le_prod_mul}
- The triangle inequality for `√weylNormSq` after `σ`. {lean New.sqrt_weylNormSq_sum_le}
- Few classes (3.5.82): a level containing the principal congruence subgroup of level `π_M π_N`, where `π_M`, `π_N` are integers of `E` with `π_M π̄_M = M` and `π_N π̄_N = N`, on at most `n_m` variables, has at most `exp(x^30)` classes; each `levelX j` qualifies. {lean New.Data.card_stdClasses_le_exp} {lean New.Data.principalLevel_le_levelX} {lean New.Data.card_X} {lean New.Data.n_mono}
- Restriction to `Y_m` (3.4.83): `weylNormSq(σ (φ|_Y)(y)) ≤ exp(x^70) N^(−∑_τ n_τ) weylNormSq(σ φ(diag(y, 1)))`, where `∑_τ n_τ = #Φ_a a − f m Δ/2` (3.2.275), with `Φ_a` the `a`-places (class 1 modulo `q₀`) and `Δ/2` the half gap. {lean New.Data.weylNormSq_restrictToY_le} {lean New.Data.sum_branchExponent} {lean New.Data.borderU} {lean New.Data.aPlaces} {lean New.Data.halfGap}
- The size budget (3.5.98, 3.5.99): `∑_{j<m} rowSizeSum(j) ≤ chainSize + errorUnit/2`, and `chainSize − #Φ_a a log N ≤ h_main − m rem + 2 ∑_p gain_p log p + 32 f a log b`. {lean New.Data.sum_rowSizeSum_le} {lean New.Data.chainSize_sub_le}
- Log bounds (1.3.142): the data's magnitude bounds give `x^70 + f m (Δ/2) log N + 2(m x^30 + x^60 + m x^50) + 32 f a log b ≤ errorUnit/2`. {lean New.Data.le_of_hasLogBound}

## Proof
1. Set `R = ∏_{j<m} exp(x^50 + rowSizeSum(j)/2) · √(exp B)`. By one kernel and a product of kernels, each kernel product applied to `φ` has `√weylNormSq` at most `R`; the coefficients sum to at most `exp(x^60)`, and there are at most `exp(x^30)^m` tuples of classes. {lean lines 366-386}
2. By the plain sum and the triangle inequality, the chain value at `diag(y, 1)` has `√weylNormSq ≤ exp(x^30)^m exp(x^60) R`. Restriction to `Y_m` and the size budget, with the log bounds, give `weylNormSq ≤ exp(B + h_main − m rem + 2 ∑_p gain_p log p + errorUnit)`. {lean lines 387-424}

## About this proof
The lift of `φ` along the chain is a finite sum of kernel products, so its size is the size of `φ` times the growth of each kernel, times the number of terms. The growth of the kernels adds up to `chainSize`, and restricting to `Y_m` saves `#Φ_a a log N`; what is left is the main amount less the remainders, with the gains at the small nonsplit primes. Everything polynomial in `x`, the class counts and the coefficient sizes is absorbed into `errorUnit`. Its user is 3.5.101, `weylNormSq_compositeLift_le`.

## Not opened
- The proofs of the lemmas listed under Uses.
- The definitions of the chain datum, the kernels, the levels and the size quantities `rowSizeSum`, `chainSize`, `h_main` and `rem`, beyond the words above.
