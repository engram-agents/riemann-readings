## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; a natural weight `m_w` at each infinite place `w`. {lean New.Exchange.exists_analyticOnNhd_eq_L_mul_gammaIntegral}
- Split tame characters: a character `ν` of `[U(1)]` of weight `m > 0` whose tame part is nontrivial exactly on a nonempty finite set `S` of finite places disjoint from its conjugate; `ν` is the character of `𝔠` and `S` its ramified places. {lean New.Exchange.SplitTameChar}
- The archimedean zeta integral: `I_m(x) = ∫ e^(−Σ_w |a_w|²) ∏_w |a_w|^(2m_w) |a|^x da` over the archimedean ideles `a`, with `|a| = ∏_w |a_w|²`. {lean New.Exchange.gammaIntegral}
- The zeta integral (`exists_zetaIntegral`): for splittings off a plane of `W′`, `V′` leaving `W`, `V`, `rk W` even, there are `C_β > 0` such that each `𝔠` has `ε_β`, `|ε_β| = C_β`, and for Schwartz `v`, integral `y` at `S`, `u = 1` and `g`, some `𝒵 : ℝ → ℂ` analytic on ℝ with `𝒵(x)`, `𝒵(1 − x)` for `x ≥ 1` given as below, and a constant-term clause not used here. {lean New.Exchange.exists_zetaIntegral}
- Its values: `𝒵(x)` (side true) and `𝒵(1 − x)` (side false) are `ε_β |α₀|^x ∏_{w ∈ S} q_w^(x − 1/2) L^S(x, ν)` times the theta integral of `(W, V)` at `g` of the cone integral of side `β` of `v`, with the standard row datum of `y`. {lean New.Exchange.thetaLarge}
- The factors: `α₀` is the scale idele of the Weil data, `q_w` the order of the residue field at `w`, and `L^S(x, ν)` the Euler product of `t ↦ ν(t / t̄)` without its factors at the places of `S` and their conjugates. {lean New.WeilData.scaleIdele} {lean New.AutChar.L}
- The smallest case: the hyperbolic plane `H` is `H ⊕ Z` for the zero space `Z`, split by the tautological splitting, which is adapted (orthonormal at the infinite places, integral at the finite ones), with signs `1` and `−1`. {lean New.Exchange.removePlanes}
- The test vector: on `Hom(H, H)`, the Fock vector of the product over `w` of the `m_w`-th powers of the diagonal variables at `w`; it is Schwartz. {lean New.Exchange.tateVector} {lean New.Exchange.isSchwartzVector_tateVector}
- Its cone integral: for an adapted splitting of `H` into a plane and a space of rank `0`, with signs `1` and `−1`, the cone integral of side `β` and exponent `x` of the test vector is `I_m(x) ω` times the vacuum, `ω` the volume of the maximal compact subgroup. {lean New.Exchange.integral_coneIntegrand_tateVector}
- The theta integral is linear in its archimedean part. {lean New.Exchange.thetaLarge_smul}
- The empty space: the theta integral of `(W, Z)` at `1`, with the vacuum and a function `Φ` at the ramified places, is `ω₀ Φ(0)`, `ω₀` the volume of `[U(Z)]`. {lean New.Exchange.thetaLarge_stdSpace_empty_vacVector_one}
- The standard datum of the tame part `χ`: it sends an integral matrix `y` of unit determinant to `χ⁻¹(det y)` and every other matrix to `0`, so it is `1` at the identity. {lean New.Exchange.stdColDatum_one_one}
- The conclusion: there are `b, b′ > 0` such that each `𝔠` of weight `m` has `η ≠ 0`, `ε`, `ε′` with `|ε| = b`, `|ε′| = b′`, and `𝒵 : ℝ → ℂ` analytic on ℝ with `𝒵(x) = ε P(x)` and `𝒵(1 − x) = ε′ P(x)` for `x ≥ 1`, `P(x) = |α₀|^x ∏_{w ∈ S} q_w^(x − 1/2) L^S(x, ν) I_m(x) η`. {lean New.Exchange.exists_analyticOnNhd_eq_L_mul_gammaIntegral}

## Proof
1. Apply the zeta integral to `(W′, V′) = (H, H)`, split by the tautological splitting so that `W = V = Z`, of rank `0`, which is even, with weights `m`. Its constants give `b = C_true` and `b′ = C_false`. {lean lines 304-314}
2. For `𝔠`, take its `ε_β`, and apply the zeta integral to the test vector, which is Schwartz, the empty matrix `y`, `u = 1` and `g = 1`. This gives `𝒵` analytic on ℝ. {lean lines 315-318}
3. The standard datum `Φ` of the tame part is the standard row datum of the empty `y`, as there is one empty matrix, and `Φ(0) = 1`, as that matrix is the identity. So the theta integral of `(Z, Z)` of the vacuum with `Φ` is `ω₀`, a nonzero total Haar mass; let `η = ω ω₀`. {lean lines 320-330}
4. On either side the cone integral of the test vector is `I_m(x) ω` times the vacuum, so by linearity its theta integral is `I_m(x) ω ω₀ = I_m(x) η`. {lean lines 331-335}
5. With these values, the zeta integral's formula reads `𝒵(x) = ε_true P(x)` and `𝒵(1 − x) = ε_false P(x)` for `x ≥ 1`, and `η ≠ 0` as `ω` is nonzero for the same reason. {lean lines 336-343}

## About this proof
This lemma specialises the zeta integral to its smallest case: the pair `(H, H)` of hyperbolic planes, with nothing left once the plane is removed, and a test vector whose cone integral is the archimedean zeta integral `I_m(x)`. The theta integral of the zero spaces is then a volume, so on both sides the zeta integral is `|α₀|^x ∏ q_w^(x − 1/2) L^S(x, ν) I_m(x)` times nonzero constants. Their moduli `b`, `b′` do not depend on the character. Classically `I_m(x)` is a constant times `∏_w Γ(x + m_w)`; that is neither proved nor used. Its user, the analytic extension and functional equation (`exists_analytic_extension_functional_equation`), reads it as `𝒵(z) = ε P(z)` and `𝒵(1 − z) = ε′ P(z)`.

## Not opened
- The proofs of the zeta integral, of the cone integral of the test vector and of the theta integral on the empty space.
- The definitions of the splittings, the Fock space and its vacuum, the cone integral, the theta integral, the standard data and the Euler product, beyond the words above.
