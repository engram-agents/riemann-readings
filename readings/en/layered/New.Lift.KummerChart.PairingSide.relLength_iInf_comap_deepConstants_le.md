## What this proof uses
- Standing assumptions: a prime `ℓ ≥ 5`, a group `Γ` over `G_ℓ`, an unramified Kummer chart of `Γ` with letters `i` and residue degree `f`, coefficients `O`, and a side `S` with its lattice of parameters; natural numbers `c`, `η`, `W`; at each letter `i` a natural number `B_i` and a sign `ε_i`. {lean New.Lift.KummerChart.PairingSide.relLength_iInf_comap_deepConstants_le} {lean New.Lift.KummerChart.IsUnramified}
- Constants and steps back: the constant of a parameter `ξ` at `i` is the part at `i` of `1 ⊗ ξ`; the letter before `i` is the letter one step back. {lean New.Lift.KummerChart.PairingSide.constantAt} {lean New.Lift.KummerChart.Letter.stepBack}
- The hypotheses (as in 7.6.387): at each `i`, `B_i + W + η ≤ (ℓ − 3)c`, `6(c + η + W) < B_i`, `ℓ` divides no nonzero integer within `6(c + η + W)` of `0` or `±B_i`, and the jumps of `S` at `i` lie in `[−η, η]` or in `ε_i [B_i, B_i + W]`. {lean New.Lift.NoMultipleNear} {lean New.Lift.FitsWindows}
- The counts: `n_i` and `r_i` bound `f` times the number of jumps of `S` at `i` in `[−η, η]` and in all, counted with multiplicity. {lean New.Lift.KummerChart.JumpLattice.jumpMultiplicity}
- Deep constants (7.6.357, 7.6.359): the deep constants at `i` lie below a point of the side's extension with no pole and the depth for few low jumps: if `ε_i = 1`, the orders `2c + η − u` on the line `u` at the level `0` and `−u` above (the raised orders `R(2c + η)`); if `ε_i = −1`, the negative-window depth. {lean New.Lift.KummerChart.PairingSide.deepConstants} {lean New.Lift.KummerChart.PairingSide.fewLowJumpsDepth}
- Lengths: the length of `U` modulo `V` is that of `U/(U ∩ V)`; the colength of a submodule is the length of the whole module modulo it. For a map `g`, the length of `U` modulo the pull-back of `V` along `g` is that of `g(U)` modulo `V`. {lean New.relLength} {lean New.relLength_comap}
- Intersections: the length of `U` modulo an intersection of finitely many submodules is at most the sum of its lengths modulo each. {lean New.relLength_iInf_le}
- One letter (7.6.381): under the hypotheses, the constants at `i` have length at most `(2c + 1)n_i + 3(W + 1)r_m + 6c n_m` modulo the deep constants at `i`, where `m` is the letter before `i`. {lean New.Lift.KummerChart.PairingSide.relLength_constantAt_deepConstants_le}

## Proof
1. For a letter `i`, the parameters whose constant at `i` is deep are the pull-back of the deep constants along the constant map. So their colength is the length of the constants at `i` modulo the deep constants, at most `(2c + 1)n_i + 3(W + 1)r_m + 6c n_m` by one letter. {lean lines 911-916}
2. Taking the letter before is a permutation of the letters, so a sum over `i` of a value at the letter before `i` is the sum over `i` of the value at `i`. {lean lines 917-919}
3. The submodule of the statement is the intersection over the letters of those in step 1, so its colength is at most the sum over `i` of the bounds of step 1. {lean lines 920-920}
4. By step 2 that sum is `Σ_i ((8c + 1)n_i + 3(W + 1)r_i)`, which is at most `11 Σ_i (n_i(c + 1) + r_i(W + 1))`, as `8c + 1 ≤ 11(c + 1)` and `3 ≤ 11`. {lean lines 921-923}

## About this proof
The work is in 7.6.381, the cost of asking for a deep constant at one letter; this lemma asks for one at every letter and pays the sum. The bound at `i` charges the jumps at the letter before as well as those at `i`, and reindexing by the letter before folds the two into one count per letter. The constant `11` is generous: `Σ_i ((8c + 1)n_i + 3(W + 1)r_i)` would do. Its user (7.6.387) takes this submodule and shows that every parameter `ξ` in it has cup products with every parameter of a side in the opposite windows that are coboundaries.

## Not opened
- The proof of 7.6.381 and of the two length lemmas.
- The definitions of the Kummer chart, the side's extension, its points, orders and depths, beyond the words above.
