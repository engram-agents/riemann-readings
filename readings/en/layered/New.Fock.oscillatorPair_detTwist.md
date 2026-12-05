## What this proof uses
- Standing assumptions: finite sets `R`, `C` with signs `ε` on `R` and `ε′` on `C`, and integers `γ`, `γ′`; `U(ε)` is the unitary group of the form with signs `ε`. The Fock space is that of `R × C` matrices, with sign `ε_r ε′_c` at the entry `(r, c)`, and `ω` is its Weil representation (`realWeil`). {lean New.Fock.oscillatorPair_detTwist} {lean New.USign} {lean New.Fock.realWeil}
- The two actions: `pairHom` sends `(g, h)` in `U(ε′) × U(ε)` to `y ↦ h y g⁻¹` on `R × C` matrices. Along it, `detTwist` gives `π(h) = (det h)^γ ω(y ↦ hy)` on `U(ε)` and `π′(g) = (det g)^γ′ ω(y ↦ yg⁻¹)` on `U(ε′)`. {lean New.Fock.pairHom} {lean New.Fock.detTwist}
- The data `FockDualPair.std`: sign `1`, row constant `γ`, column constant `γ′ + |R|`, and the variables `R × C` themselves, `|R|` the number of rows; `swap` exchanges rows and columns and the two constants and negates the sign. {lean New.FockDualPair.std} {lean New.FockDualPair.swap}
- Oscillator pairs: `π` and `π′` form one for data `T` if `π` is an oscillator representation for `T`, `π′` one for `T.swap`, and each `π(h)` commutes with each `π′(g)`. {lean New.OscillatorPair}
- Oscillator representations (for `T` with rows `R`, signs `ε`, variables `ι`): `π` is strongly continuous, preserves the Fock form, has norm `O(‖h‖^|ι|)` and the row action of `T` as derivative on the vectors `v_P` of polynomials `P`, and gives `⟨v_P, π(z) v_P⟩ > 0` for positive definite `z ∈ U(ε)` and termwise harmonic `P ≠ 0`. {lean New.OscillatorRep}
- Termwise harmonic: no monomial of `P` has two variables of one column from rows of opposite signs. {lean New.FockDualPair.IsTermwiseHarmonic}
- The rows (`oscillatorRep_detTwist_inr`): `π` is an oscillator representation for `FockDualPair.std`. {lean New.Fock.oscillatorRep_detTwist_inr}
- The columns (`oscillatorRep_detTwist_inl`): `π′` is one for its `swap`. {lean New.Fock.oscillatorRep_detTwist_inl}

## Proof
1. The rows and the columns give the first two conditions; it remains that `π(h)` and `π′(g)` commute. {lean lines 596-596}
2. In `U(ε′) × U(ε)`, `(1, h)` and `(g, 1)` commute. {lean lines 597-597}
3. By step 2 both orders give `(g, h)`; as `pairHom` and `ω` are homomorphisms and scalars commute, both `π(h) π′(g)` and `π′(g) π(h)` are `(det h)^γ (det g)^γ′ ω(y ↦ h y g⁻¹)`. {lean lines 598-598}

## About this proof
This lemma assembles the oscillator pair of the dual pair `U(ε) × U(ε′)` on `R × C` matrices: `U(ε)` acts on the rows and `U(ε′)` on the columns, each by the Weil representation twisted by a power of the determinant. The derivatives and the positivity are proved for each side separately; what this lemma adds is that the two actions commute, because multiplying a matrix on the left and on the right commute. Of its users, `isEdge_of_isJointHarmonic` takes the pair at each infinite place, and `prod_mem_holomorphicData` uses only its column half.

## Not opened
- The proofs of the row and column halves.
- The definitions of the Fock space, the Weil representation and the row action, beyond the words above.
