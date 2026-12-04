## What this proof uses
- Standing assumptions: a totally complex number field `K` in the algebraic closure `Ω` of `ℚ`, `G = Gal(Ω/K)`, a commutative ring `R`, a prime `ℓ`, `r ≠ 0`, a level `q ≥ 1`, a finite index set `ι`, and an open normal subgroup `U` of `G`. {lean New.IsLargeLevel.SplitPlaces.hasFewCocycles_of_central} {lean New.Ω}
- Split places for `U` at levels `m` and `q`: `U` fixes the `m`-th roots of unity and `m` divides `q`; distinct primes `v_i`, `i ∈ ι`, prime to `q`, each with a place above it whose Frobenius `φ_i` lies in `U`; inertia above every prime prime to `q` lies in `U`. {lean New.IsLargeLevel.SplitPlaces}
- The set `I`, for split places: the union of the inertia groups above the primes prime to `q` other than the `v_i`. It lies in `U` and is stable under conjugation. {lean New.IsLargeLevel.SplitPlaces} {lean New.IsLargeLevel.SplitPlaces.mem_and_conj_mem}
- Detecting roots: every `y` in `Ωˣ` whose `m`-th power is a `q`-unit fixed by `U`, and which every `φ_i` fixes, is fixed by all of `U`. {lean New.IsLargeLevel.SplitPlaces.FrobeniiDetectRoots} {lean New.IsLargeLevel.fixedSUnits}
- The modules: a discrete `G`-module `W` over `R` is good for `n`, `Q` and `σ` when it is finite, killed by `n` and fixed by the subgroup `Q`, and `ρ(σ) − 1` is injective on it. {lean New.DiscreteModule.FiniteKilledFixedInj}
- Trivialised cocycles: pairs of a map `f` from the places of `Ω` above `q` and infinity to `W` and a continuous `c : G → W` vanishing on `I`, with `g f(w) = f(g w) + c(g)`. `W` has few of them, for `k`, when they are at least one and at most `#W^k`. {lean New.DiscreteModule.trivialisedCocycles} {lean New.PlaceAboveLevel} {lean New.DiscreteModule.HasFewCocycles}
- The cyclotomic character: `cyc` is the `ℓ`-adic cyclotomic character of `G`; the character modulo `ℓ^r` is its reduction, and its value modulo `ℓ` is read off from it, as `ℓ` divides `ℓ^r`. {lean New.cyclotomicChar} {lean New.cyclotomicCharMod_prime_pow_eq} {lean New.cyclotomicCharMod_eq_of_dvd} {lean New.cyclotomicCharMod_eq_one_of_dvd}
- An open Sylow subgroup: for a prime `ℓ` and `U` open normal, some open subgroup `P ⊇ U` has index prime to `ℓ`, and each of its elements has a power `g^(ℓ^j)` in `U`. {lean New.DiscreteModule.exists_open_sylow}
- From detecting roots: let `σ` be central modulo `U` and fix the `ℓ`-th roots of unity, `ℓ` dividing `m`. If `y^ℓ` is a `q`-unit fixed by `U` and the `φ_i` fix `y`, every `g` fixing `y^ℓ` fixes `σ(y)/y`. {lean New.IsLargeLevel.SplitPlaces.fixes_sub_of_frobeniiDetectRoots}
- A normaliser: if `P` is open of index prime to `ℓ` and contains every commutator `[σ, g]`, some open `B ⊇ P` normalises `P` and contains `σ`, with the index of `P` in `B` and the index of `B` both prime to `ℓ`. {lean OpenSubgroup.exists_le_normal_mem_coprime_index}
- Dévissage: let `n = ℓ^j` and `P` normal, each element with an `ℓ`-power in `Q`. A property of the modules good for `n`, `Q` and `σ` that holds for those killed by `ℓ` and fixed by `P`, and is stable under extensions, holds for all. {lean New.DiscreteModule.devissage_induction}
- Higman's criterion relative to `Q` of finite index: some additive `τ` on `W` has `Σ g τ g⁻¹ = 1` over coset representatives. A module good for `n` and `Q`, with `n` prime to the index of `Q`, satisfies it. {lean New.DiscreteModule.IsHigmanProjective} {lean New.DiscreteModule.FiniteKilledFixedInj.isHigmanProjective_of_coprime}
- The exact count over `B` (`B` open, containing `U` and `σ`): with the fixing condition above, `σ` fixing the `ℓ`-th roots of unity and `U ⊆ Q ⊆ B`, `Q` fixing the `ℓ`-th roots of unity, a `B`-module good for `ℓ`, `Q` and `σ` and Higman-projective relative to `Q` has exactly `#W^(#(ι × G/B) + 1)` trivialised cocycles. {lean New.IsLargeLevel.SplitPlaces.card_trivialised_restrict_of_isHigmanProjective}
- Extensions: in a short exact sequence `0 → W₁ → W → W₂ → 0`, if `W₁` and `W₂` have few trivialised cocycles, so has `W`; goodness passes from `W` to `W₂`. {lean New.DiscreteModule.trivialisedCocycles.hasFewCocycles_of_isShortExact} {lean New.DiscreteModule.FiniteKilledFixedInj.right_of_isShortExact}
- Lifting from an upper bound: for `σ` central modulo `U`, if every module good for `ℓ`, `U` and `σ` has few cocycles for `k`, and the Higman-projective ones at least `#W^k`, then along `W₁ → W → W₂` with `W` good every trivialised cocycle of `W₂` lifts to `W`. {lean New.DiscreteModule.trivialisedCocycles.map_range_eq_top_of_hasFewCocycles}
- Lifting by corestriction: let `B` be open of index prime to `ℓ`, containing the conjugation-stable set `I`, and `π : W → W₂` onto, with `I` fixing `W` and `ℓ` killing `W₂`. If cocycles of `W₂` lift to `W` for `B`, they lift for `G`. {lean New.DiscreteModule.trivialisedCocycles.map_range_eq_top_of_restrictTo}
- The exact count for modules killed by `ℓ`: with the fixing condition above and `σ` fixing the `ℓ`-th roots of unity and central modulo `U`, if trivialised cocycles lift along every `W₁ → W → W₂` with `W` good for `ℓ`, `U` and `σ`, then every such `W` has exactly `#W^(#ι + 1)` of them. {lean New.IsLargeLevel.SplitPlaces.card_trivialised_eq_of_map_range_eq_top}

## Proof
1. As `ℓ` divides `ℓ^r` and `cyc(σ) = 1`, the character of `σ` modulo `ℓ` is `1`. {lean lines 714-722}
2. An open Sylow subgroup gives `P ⊇ U` of index prime to `ℓ`, each element with an `ℓ`-power in `U`. {lean lines 723-724}
3. From detecting roots, with `ℓ` dividing `ℓ^r` and every `[σ, g]` in `U`: if `y^ℓ` is a `q`-unit fixed by `U` and the `φ_i` fix `y`, every `g` fixing `y^ℓ` fixes `σ(y)/y`. {lean lines 725-729}
4. The split places for `ℓ^r` serve as split places for `ℓ`, as `ℓ` divides `ℓ^r`. {lean lines 730-735}
5. As every `[σ, g]` lies in `U ⊆ P`, a normaliser gives `B ⊇ P` containing `σ`, with both indices prime to `ℓ`; so `U ⊆ B`. {lean lines 736-741}
6. Let `k = #(ι × G/B) + 1`. Every `B`-module good for `ℓ`, `U` and `σ` has few trivialised cocycles for `k`. {lean lines 742-762}
   1. By dévissage along `P` and extensions, it is enough that the module is also fixed by `P`. {lean lines 750-753}
   2. Then it is Higman-projective relative to `P`, as `ℓ` is prime to the index of `P` in `B`. Each `g ∈ P` has `g^(ℓ^j) ∈ U`, so `P` fixes the `ℓ`-th roots of unity, and the exact count over `B` gives `#W^k`. {lean lines 754-762}
7. The `B`-modules good for `ℓ`, `U` and `σ` that are Higman-projective relative to `U` have at least `#W^k` trivialised cocycles, by the exact count over `B` with `Q = U`. {lean lines 763-770}
8. So along `W₁ → W → W₂` with `W` a `G`-module good for `ℓ`, `U` and `σ`, every trivialised cocycle of `W₂` lifts to `W`. {lean lines 771-789}
   1. Over `B`, by lifting from the upper bound of step 6 and step 7. {lean lines 775-782}
   2. Over `G`, by corestriction: `B` has index prime to `ℓ` and contains `I ⊆ U`, `I` fixes `W`, and `ℓ` kills `W₂`. {lean lines 783-789}
9. By dévissage of `V` along `U`, with extensions, it is enough to treat `W` good for `ℓ`, `U` and `σ`. Step 8 and the exact count for modules killed by `ℓ` give exactly `#W^(#ι + 1)` trivialised cocycles, so few. {lean lines 790-796}

## About this proof
The theorem is an upper bound in the spirit of the Greenberg–Wiles formula: given an element `σ` that is central modulo `U`, has cyclotomic character `1` and acts without fixed points on `V`, it bounds the cocycles of `V` that are trivial at the places above `q` and infinity and on `I`. The proof first counts exactly for modules killed by `ℓ`. Over a subgroup `B` normalising an `ℓ`-Sylow group, the count is squeezed to its maximum, so cocycles lift along exact sequences, over `B` and by corestriction over `G`; this makes the count exact. A dévissage then passes from `ℓ` to `ℓ^r`. Its user is the lower-bound half of the Greenberg–Wiles formula, `exists_card_cocycles_le`.

## Not opened
- The proofs of the lemmas listed under Uses.
- The definitions of split places, the `q`-units and Higman's criterion, beyond the words above.
