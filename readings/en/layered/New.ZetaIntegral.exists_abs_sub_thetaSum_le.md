## What this proof uses
- Standing assumptions: a number field `K`, a finite idele `𝔡` of `K`, and a real `r` with `0 < r < 1`. {lean New.ZetaIntegral.exists_abs_sub_thetaSum_le}
- Ideles: an idele `b = (u, ξ)` has a unit `u` of `K ⊗ ℝ` and a finite idele `ξ`; the principal ideles are the image of `K^×`; the module `|b|` is the absolute value of the norm of `u` times the module `|ξ|` of `ξ`. {lean New.ZetaIntegral.principalIdeles} {lean New.ZetaIntegral.ideleModule}
- Tents and theta sums: the tent of radius `ρ` is `max(ρ − dist(u, 1), 0)` at `(u, ξ)` if `𝔡(ξ − 1)` is integral and `0` otherwise; `Θ_ρ(b)` is its sum over `γb`, `γ` running over the principal ideles. {lean New.ZetaIntegral.adelicTent} {lean New.ZetaIntegral.thetaSum}
- A fundamental domain: for some `R > 0`, the closed ball of radius `R` in `K ⊗ ℝ` times the integral finite adeles is compact and contains a measurable set of volume one into which exactly one element of `K` translates each adele. {lean New.exists_hasFundDomain} {lean New.HasFundDomain}
- A lattice: the image of `K` is then a lattice of covolume one, in particular discrete. {lean New.HasFundDomain.isCovolOneLattice}
- Discreteness: if the image of `K` in the adeles is discrete, so are the principal ideles, which map continuously and injectively to it. {lean New.ZetaIntegral.discreteTopology_principalIdeles}
- The estimate: there are `δ > 0` and `C > 0` such that for every `l > 0` some `i` has `|i − Θ_(r/3)(b)| ≤ C l^δ Θ_r(b)` for all ideles `b` of module `l`. {lean New.ZetaIntegral.exists_abs_sub_thetaSum_le_mul_rpow}

## Proof
1. Take `R > 0` and a fundamental domain of volume one for the image of `K` in the adeles, inside the ball of radius `R` times the integral finite adeles, and take `δ` and `C` from the estimate. {lean lines 432-437}
2. The image of `K` is a lattice, so discrete, and so are the principal ideles: that is (a). For (b), fix `l > 0` and its `i`: as `Θ_r(b) ≤ |Θ_r(b)|` and `C l^δ ≥ 0` as `C > 0` and `l > 0`, the estimate gives the bound. {lean lines 438-441}

## About this proof
This packages the theta-sum estimate in the form its user needs, the continuation to `s = 1` of the Euler product of a Hecke character (`exists_analyticAt_one_mul_eulerProd`): the unfolding there needs the principal ideles to be discrete, and the common approximation there takes a bound with `|Θ_r(b)|`. The work is in the estimate itself, which this proof only quotes.

## Not opened
- The proof of the estimate: Blichfeldt's lemma moves `b` by a principal idele to a small idele, and `Θ_(r/3)(b)` becomes a Riemann sum, over the cells of the fundamental domain, for an integral that depends only on `|b|`.
- The proofs that the fundamental domain exists and that it makes the image of `K` a lattice.
