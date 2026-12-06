## What this proof uses
- Standing assumptions: a prime `p`, `O_C` the ring of integers of `ℂ_p`, and the structure `CrysPeriodAlgebra` on `A_max`; `𝔡(D)` the ideal `pdIdeal` of `D`; the tests, the `p`-torsion-free `p`-complete `A_max`-algebras `D`. {lean New.Variety.compatibleRootsAreLines_crysTest} {lean New.Variety.CrysPeriodAlgebra} {lean New.Variety.CrysTest}
- Reduction: on tests, `D ↦ D/𝔡(D)` is a functor to `O_C`-algebras, the algebra structure coming through `integersToPdQuotient : O_C → A_max/𝔡(A_max)`. {lean New.Variety.pdReduction} {lean New.Variety.integersToPdQuotient}
- Roots of unity: `c ↦ ε^c` is a chosen homomorphism from `(ℚ, +)` to the multiplicative monoid of the tilt `O^♭` of `O_C`, with `(ε^c)^♯` a primitive root of unity of order the denominator of `c`, `♯` the untilt `O^♭ → O_C`. {lean New.Period.epsPow} {lean New.Variety.epsPowNNRat}
- Root systems (`compatibleRootsAt`): for a test `A` and `y ∈ A/𝔡(A)`, they send a test `D` to the pairs of a map `f : A → D` and a character `s`, a monoid map from `(ℚ≥0, +)` to `(D/𝔡(D), ·)`, with `s(1)` the image of `y` under `f`; on the product with `Bℕ`, the one-object category with endomorphisms `ℕ`, the generator of `ℕ` multiplies `s` by `c ↦ (ε^c)^♯` and fixes `f`. {lean New.Variety.compatibleRootsAt}
- The conclusion (`CompatibleRootsAreLines`): for every test `A` and unit `y` of `A/𝔡(A)`, the projection of the root systems of `y` to `Hom(A, −)` is bijective on cohomology in every degree, with coefficients `B_max ⊗ D` (`crysPeriodCoeff`). {lean New.Variety.CompatibleRootsAreLines} {lean New.Variety.crysPeriodCoeff}
- The envelope: for a test `A` and `y₀ ∈ A`, `E` is the divided power envelope of `A[ℚ≥0]` along `y₀ − v`, `v^c` standing for the basis element at `c`; it is a test, with the map `i : A → E` and the character `v : c ↦ v^c`. {lean New.Variety.lineEnvelope} {lean New.Variety.lineEnvelope.incl} {lean New.Variety.lineEnvelope.var}
- The envelope represents root systems: `v` modulo `𝔡` with `i` is a root system of the class `y` of `y₀` at `E`, and for every test `B` each root system of `y` at `B` comes from exactly one map `E → B`. {lean New.Variety.lineEnvelope.point} {lean New.Variety.bijective_pointMap_lineEnvelope_point}
- Lines from acyclicity: for categories `C`, `C′`, let an isomorphism identify a functor `Y` on `C × Bℕ`, restricted to `C`, with `Hom(E, ψ −)` for `ψ : C ⥤ C′`, let `q : Y → Hom(A, −)` be induced by `i : ψ A → E`, and let the generator of `ℕ` act through it by precomposition with `g : E → E`. {lean New.Variety.IsLine.of_acyclic}
- Its conclusion: if restriction along `ψ` is bijective on the cohomology of `Hom(E, −)` with coefficients `F′`, an abelian-group-valued functor on `C′`, and `F′(i)`, `F′(g)` are Koszul exact, then `q` is bijective on cohomology in every degree, with coefficients `F′ ∘ ψ`. {lean New.Variety.IsLine.of_acyclic} {lean New.Variety.IsAcyclicAt}
- Koszul exact (`KoszulExact`): `F′(i)` is injective, every fixed point of `F′(g)` lies in its image, and `z ↦ F′(g) z − z` is onto. {lean New.Variety.KoszulExact}
- Isomorphisms: an isomorphism induces bijections on cohomology in every degree. {lean New.Variety.IsCohomEquiv.of_isIso}
- Lifting characters: for a test `S` and a commutative monoid on which the `p`-th power is bijective, composing with `S → S/𝔡(S)` is a bijection from its monoid maps into `S` to those into `S/𝔡(S)`. {lean New.Variety.IsCompleteTorsionFree.monoidHom_lift_bijective}
- Untilts: `integersToPdQuotient` sends the untilt `b^♯` of `b ∈ O^♭` to the class of the image of its Teichmüller lift `[b]`. {lean New.Variety.integersToPdQuotient_untilt}
- Koszul exactness on the envelope: if the class of `y₀` modulo `𝔡(A)` is a unit and `γ` is an endomorphism of `E` that fixes `A` and multiplies each `v^c` by `[ε^c]`, then `B_max ⊗ −` makes the images of `i` and `γ` Koszul exact. {lean New.Variety.koszulExact_lineEnvelope}

## Proof
1. Take a test `A` and a unit `y` of `A/𝔡(A)`, the class of some `y₀ ∈ A`. Let `E` be the envelope of `y₀`, with `i` and `v`; by its representation, the root systems of `y` at each test `B` are the maps `E → B`. {lean lines 679-690}
2. The generator of `ℕ` sends the root system `(v, i)` at `E` to another, which comes from an endomorphism `γ` of `E`. Lines from acyclicity apply with `ψ` the identity (acyclic by Isomorphisms), `F′ = B_max ⊗ −`, `i` and `g = γ`. {lean lines 691-695}
3. `γ(v^c) = [ε^c] v^c` holds modulo `𝔡`, as the generator multiplies by `(ε^c)^♯`, which Untilts sends to the class of `[ε^c]`. As the `p`-th power is bijective on `(ℚ≥0, +)`, Lifting characters makes it hold in `E`. {lean lines 696-702}
4. `γ` fixes the image of `A`, as the generator does not change the map `f`. So Koszul exactness on the envelope gives the last hypothesis. {lean lines 703-705}

## About this proof
This is the crystalline half of "root systems form lines". On tests, the root systems of a unit `y` modulo `𝔡` are represented by the divided power envelope `E` of `A[ℚ≥0]` along `y₀ − v`, `y₀` a lift of `y`, and the twist of `ℕ` is an endomorphism `γ` of `E` that multiplies `v^c` by `[ε^c]`. The criterion for lines then reduces everything to Koszul exactness after `B_max ⊗ −`. Its user is the crystalline comparison for charts (`hasCrysComparison_chart`).

## Not opened
- The proofs of the envelope's representation, Koszul exactness on the envelope, lines from acyclicity, Lifting characters and Untilts.
- The definitions of the divided power envelope, of cohomology on `C × Bℕ`, and of `crysPeriodCoeff`, beyond the words above.
