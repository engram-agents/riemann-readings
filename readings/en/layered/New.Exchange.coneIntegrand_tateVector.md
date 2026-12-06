## What this proof uses
- Standing assumptions: a field `E` with a CM type and Weil data; a space `W` of rank `0` and a space `W′` over `E`, the signs `s′` of `W′` taking each of `1` and `−1` once; a base-adapted splitting `A` of `W′` over `W` along a line; weights `m_w ∈ ℕ` at the infinite places `w`; a side `β`; a real `z`. {lean New.Exchange.coneIntegrand_tateVector} {lean New.Exchange.IsBaseAdapted}
- The test vector of `W′`: on `Hom(W′, W′)`, the Fock vector of the product over `w` of the `m_w`-th powers of the diagonal variables at `w`. {lean New.Exchange.tateVector}
- The maximal compact subgroup: the `k` in the adelic unitary group of `W′` that are unitary at each infinite place and in `GL(Ô)` at the finite ones. {lean New.maxCompact}
- The cone integrand of side `β` and exponent `z`: for `A` on both sides, at `(k, a)` with `k` in the maximal compact subgroup and `a` an archimedean idele, the line term of side `β` at `a` of the vector acted on by `k`'s archimedean part in the Weil representation, with the target weight of `m` and `0` on the source, times `∏_w (a_w/|a_w|)^(2m_w) |a|^z`. Here `|a| = ∏_w |a_w|²`. {lean New.Exchange.coneIntegrand} {lean New.ideleAbs} {lean New.Exchange.realIdele}
- The compact part: a unitary `g_w` of the sign matrix lies in the unitary group of the identity exactly when `g_w` commutes with the signs. {lean New.mem_maxCompactU}
- The test vector is fixed: if the signs take each of `1` and `−1` once and `g`, a point of the archimedean unitary group, has each component commuting with them, then `(1, g)` in the Weil representation, with the target weight of `m` and `0` on the source, fixes the test vector. {lean New.Exchange.realPairWeil_tateVector}
- The line term of the test vector: if `W′` has rank `2`, the line term of side `β` at any `a` sends the test vector to `e^(−Σ_w |a_w|²) ∏_w conj(a_w)^(2m_w)` times the vacuum. {lean New.Exchange.lineTermReal_tateVector} {lean New.Fock.vacVector}
- Ideles have no zero component: each `a_w` of an archimedean idele `a` is nonzero. {lean New.piUnits_val_apply_ne_zero}

## Proof
1. Write the point as `(k, a)`. {lean lines 398-412}
   1. At each `w`, since `a_w ≠ 0`, `(a_w/|a_w|)² conj(a_w)² = |a_w|²`, so `(a_w/|a_w|)^(2m_w) conj(a_w)^(2m_w) = |a_w|^(2m_w)`. {lean lines 401-408}
   2. Each `k_w` is unitary, so by the compact part it commutes with the signs, and `k` fixes the test vector. `W′` has rank `2`, as `s′` is a bijection onto `{1, −1}`, so the line term gives `e^(−Σ_w |a_w|²) ∏_w conj(a_w)^(2m_w)` times the vacuum. {lean lines 409-412}
2. The cone integrand is then the vacuum times `∏_w (a_w/|a_w|)^(2m_w) |a|^z e^(−Σ_w |a_w|²) ∏_w conj(a_w)^(2m_w)`, and step 1.1 at each `w` turns this number into `e^(−Σ_w |a_w|²) |a|^z ∏_w |a_w|^(2m_w)`. {lean lines 413-415}

## About this proof
The cone integrand of the test vector has a closed form, and three facts give it. The compact variable `k` drops out, because each of its archimedean components commutes with the signs and so fixes the test vector. The line term of the test vector is a Gaussian times the conjugate powers `conj(a_w)^(2m_w)`, and the phase `∏_w (a_w/|a_w|)^(2m_w)` turns these into the real powers `|a_w|^(2m_w)`. Its user is `integral_coneIntegrand_tateVector`.

## Not opened
- The proofs of the compact part, of the test vector being fixed, and of the line term of the test vector.
- The definitions of the line term, the Weil representation, the Fock space and its vacuum.
