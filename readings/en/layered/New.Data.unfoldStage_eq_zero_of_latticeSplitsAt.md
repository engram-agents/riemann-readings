## What this proof uses
- Standing assumptions: data `D` with CM field `E`, prime `N` and the integer `π` of `E` with `π π̄ = N`; a tame character `ϑ` with places `Q`; a ramified source form `φ` (3.5.44) with a linear form `λ` on its values; points `(ξ_i, y_i)` of `U(Y_i)`; and `j` with `2j + 2 ≤ 2ϱ + 1`. {lean New.Data.unfoldStage_eq_zero_of_latticeSplitsAt} {lean New.Data.TameChar} {lean New.Data.SourceForm} {lean New.Data.ramifiedSourceForms} {lean New.Data.Y} {lean New.Data.ϱ}
- The function: `𝒲_{2j+2}` is the function on `U(Y_{2j+2})` that the first `2j + 2` unfolding steps leave (3.3.342). `Y_{2j+2}` is graded as a definite part `X_{2j+2}` plus a string (3.3.156), with Bessel group `R_{2j+2}`. {lean New.Data.unfoldStage} {lean New.Data.gradingY} {lean New.Grading.besselGroup}
- Splitting (3.3.89): the lattice `Λ′` of a finite point `g_f` splits along `X` at a place `w` if there its projection to the span of the string lies in `Λ′`. {lean New.Grading.LatticeSplitsAt}
- The primes `w` dividing `π` (3.2.417) are split of degree one above `N`, so `N` lies in each (3.2.420), and none has its conjugate among them (3.2.473). {lean New.Data.piNPlaces} {lean New.Data.isSplitLevel_piNPlaces} {lean New.IsSplitLevel.natCast_level_mem} {lean New.Data.isSplitSquarefree_piNIdele}
- Level places (3.2.465, 3.2.308): the chosen places, which lie above `p₀` and `p₁`, and the places of `Q`. `levelY` is the subgroup of `K₀` of elements reducing to `1` at all of them (3.2.491). {lean New.Data.levelPlaces} {lean New.Data.range_chosenPlace} {lean New.Data.IsChosen} {lean New.Data.levelY} {lean New.levelOf}
- No level place above `N`: neither a place above `N` nor its conjugate is chosen (3.5.28), and a place `w` with `w` or `w̄` dividing `π` is not in `Q` (3.3.365). {lean New.Data.not_isChosen_of_N_mem} {lean New.Data.notMem_Q_of_mem_piNPlaces}
- Scalings (3.5.31, 3.5.33): a scaling at `w` is an integral idele of norm one that is `1` off `w` and `w̄`. The chosen scaling `z_w` is one (3.5.34). {lean New.Data.IsScalingAt} {lean New.Data.scalingGenerator} {lean New.Data.isScalingAt_scalingGenerator}
- Splitting and scalings (3.3.94): if `Λ′` splits along `X` at `w ≠ w̄` and `z` is integral, unitary and `1` off `w` and `w̄`, then the conjugate by `g_f` of the scaling of `X` by `z` (the identity on the string) lies in `maxCompactAt w`, the elements of `K₀` that are `1` away from `w` and `w̄`. {lean New.Grading.LatticeSplitsAt.conj_scalarFin_mem} {lean New.maxCompactAt}
- Maximal level: if neither `w` nor `w̄` is among the places `u_i`, then `maxCompactAt w` lies in `levelOf` of the `u_i`. {lean New.maxCompactAt_le_levelOf}
- Vanishing (3.3.363): if the conjugate by `g_f` of the scaling of `X` by `z_w` lies in `levelY`, then `𝒲_{2j+2}` vanishes at `γ (g_∞, g_f)` for every `γ` in `R_{2j+2}` and every archimedean point `g_∞`. {lean New.Data.unfoldStage_eq_zero_of_scalingGenerator}

## Proof
1. The chosen scaling `z_w` is integral and `1` off `w` and `w̄` (3.5.34). {lean lines 1079-1079}
2. `w̄ ≠ w`: otherwise the conjugate of `w` would divide `π` as well, which 3.2.473 excludes. {lean lines 1080-1081}
3. The level is maximal above `w`. `N` lies in `w`, so neither `w` nor `w̄` is chosen (3.5.28), and neither is in `Q` (3.3.365), so neither is a level place. {lean lines 1082-1089}
4. By 3.3.94 and steps 1 and 2, the conjugate by `g_f` of the scaling by `z_w` lies in `maxCompactAt w`, so in `levelY` by step 3. Then 3.3.363 gives `𝒲_{2j+2}(γ (g_∞, g_f)) = 0`. {lean lines 1090-1091}

## About this proof
This is the vanishing of an unfolding stage (3.3.366) at points whose lattice splits at a prime `w` dividing `π`. A ramified source form is one whose translates by `z_w^i`, `0 ≤ i < N − 1`, sum to zero at each prime `w` dividing `π`, and 3.3.363 turns that into vanishing whenever the conjugated scaling lies in the level. A split lattice is what lets the scaling of `X` by `z_w` map the lattice of `g_f` into itself, and since the level places avoid `w` and `w̄`, the level puts no condition there. Its user is 3.3.367, which bounds the lattices at which `𝒲` does not vanish.

## Not opened
- The proofs of 3.3.363, 3.3.94, 3.5.28 and 3.3.365.
- The definitions of the unfolding stages, the Bessel group and the levels, beyond the words above.
