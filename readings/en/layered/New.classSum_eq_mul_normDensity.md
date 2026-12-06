## What this proof uses
- Standing assumptions: a CM field `E` with Weil data, its finite adeles `𝔸_f` and adeles `𝔸`; a finite index set `κ`, `n = |κ|`; `G_f` the unitary group of `x* x` over `𝔸_f`, `K₀` its stabiliser of `Ôⁿ`, and `Γ` its rational points. {lean New.classSum_eq_mul_normDensity} {lean New.Gf}
- The hypotheses: `n ≥ 3`; `K` is a level, an open subgroup of `K₀`; `Φ₀ ≥ 0` on the finite vectors is locally constant, of compact support and `K`-invariant; `α ∈ E` is self-adjoint with `α_v > 0` at every infinite place `v`, `α_v` the real part of its CM embedding at `v`. {lean New.IsLevel}
- The class sum: for `w` on `G_f`, the class sum of level `K` is the sum over the double cosets `Γ g K`, at a chosen representative `g`, of `w(g)` divided by the order of `Γ ∩ g K g⁻¹`. {lean New.classSum}
- The density: the density of `Φ₀` at `α` is the integral over the self-adjoint finite adeles `z` of the integral of `Φ₀(x) ψ_f(z (x* x − α)/2)` over the finite vectors `x`, for the measures giving the codifferent the volume `1` and `Ô` the volume `volÔ`. {lean New.normDensity}
- Norms kept: for `h` in the adelic unitary group and a rational vector `ξ`, the vector `h⁻¹ ξ` has the norm `ξ* ξ`. {lean New.star_adeleMatrix_mulVec_dotProduct}
- The test function: for `Φ₀` Schwartz–Bruhat on the finite vectors, there is a datum `f` whose Schrödinger function is `Ψ(x) = exp(−Σ_v (x* x)_v) Φ₀(x_f)`, a Gaussian at the infinite places times `Φ₀`. {lean New.SiegelWeil.exists_mixedValue_eq_gaussian_mul} {lean New.IsSchwartzBruhat}
- Siegel–Weil, convergence: if `n ≥ 3`, `Ψ` is the Schrödinger function of a datum and `α ≠ 0` is self-adjoint, then for each adelic `h` the sum of `Ψ(h⁻¹ ξ)` over the rational `ξ` with `ξ* ξ = α` converges, and it is invariant under `Γ` on the left. {lean New.SiegelWeil.siegel_weil_fourierCoeff}
- Siegel–Weil, the integral: with `P(z)` the integral of `Ψ(x) ψ(z (x* x − α)/2)` over the adelic vectors `x`, `P` is integrable and under the same hypotheses the integral of that sum over the quotient is the quotient's volume times `|D_E|^(1/4) ∫ P`; `z` has Lebesgue measure at the infinite places and gives the codifferent the volume `1`. {lean New.SiegelWeil.siegel_weil_fourierCoeff}
- Fubini: that integral `P(z)` is the product over the infinite places of `e(α_v z_v)` times the `n`-th power of `∫_ℂ exp(−(1 + 2πi z_v)|u|²) du`, times the integral over the finite vectors at `z_f`. {lean New.integral_gaussian_mul_stdAddChar}
- Laplace's integral: for `n ≥ 2` and `a ≥ 0`, the integral over real `t` of `e(a t)` times the `n`-th power of that Gaussian integral at `t` is `πⁿ a^(n−1) e^(−a)/(n − 1)!`. {lean New.integral_fourierChar_mul_gaussian_pow}
- Class sums as integrals: if a real `w` on `G_f` is right invariant under the level `K` and, read on the adelic group, left invariant under `Γ`, its class sum is `[K₀ : K]` times its integral over the adelic quotient. {lean New.classSum_eq_mul_integral}

## Proof
1. Take the Fourier coefficient at `α` of the Siegel–Weil formula for one vector, applied to `Φ₀` times a Gaussian. `Φ₀`, read in `ℂ`, is Schwartz–Bruhat, and `Ψ(x) = exp(−Σ_v (x* x)_v) Φ₀(x_f)` on the adelic vectors. {lean lines 681-689}
2. `Ψ` is the Schrödinger function of a datum `f`, by the test function. {lean lines 690-693}
3. Let `gauss_v(t) = e(α_v t) (∫_ℂ exp(−(1 + 2πit)|u|²) du)ⁿ`, `F(z_f)` the inner integral of the density, and `P(z)` the product of the `gauss_v(z_v)` and `F(z_f)`. By Fubini `P` is the Siegel–Weil integral; as `α ≠ 0` (`α_v > 0`), Siegel–Weil applies to `f` and `P`. {lean lines 694-704}
4. On the vectors of norm `α` the Gaussian is the constant `c = exp(−Σ_v α_v) ≠ 0`, as `h⁻¹ ξ` keeps the norm. So the Siegel–Weil sum at adelic `h` is `c` times the sum of `Φ₀(h_f⁻¹ ξ)` over `ξ* ξ = α`, `h_f` its finite part; dividing by `c`, at `h = (1, h_f)`, gives convergence. {lean lines 705-719}
5. By Laplace's integral at `a = α_v` (with `n ≥ 2`), `∫ gauss_v = πⁿ α_v^(n−1) e^(−α_v)/(n − 1)!`, and `∫ P` splits as the product of the `∫ gauss_v` and `∫ F`, the density; so `∫ P` is `c` times `C` times the density, `C` the product over `v` of `πⁿ α_v^(n−1)/(n − 1)!`. {lean lines 720-729}
6. Dividing the Siegel–Weil mean by `c`, the integral of the sum over the quotient is its volume times `|D_E|^(1/4) C` times the density. {lean lines 730-733}
7. The sum is left invariant under `Γ`, again dividing by `c`, and right invariant under `K`, as `Φ₀` is `K`-invariant. {lean lines 734-747}
8. Class sums as integrals, applied to the sum and to `1`, write both class sums as `[K₀ : K]` times integrals over the quotient; the integral of `1` is the volume, which gives the identity. {lean lines 748-750}

## About this proof
This is Siegel's formula for the mean number of vectors of given norm, value by value: the Siegel–Weil formula for one vector, at its Fourier coefficient `α`, applied to `Φ₀` times a Gaussian at the infinite places. On the sphere `ξ* ξ = α` the Gaussian is a constant, so it divides out, and its real integrals give the sphere masses `πⁿ α_v^(n−1)/(n − 1)!`. Its users are Siegel's formula as an upper bound at one norm (4.6.195) and the mass recursion.

## Not opened
- The proofs of the Siegel–Weil Fourier coefficient, the test function, Fubini, Laplace's integral, the class sums as integrals and the norm of `h⁻¹ ξ`.
- The definitions of the Schrödinger model, the adelic quotient and its measure, and the index `[K₀ : K]`, beyond the words above.
