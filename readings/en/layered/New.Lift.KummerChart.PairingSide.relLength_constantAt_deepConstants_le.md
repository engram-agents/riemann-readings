## What this proof uses
- Standing assumptions: a prime `ℓ ≥ 5`, a group `Γ` over `G_ℓ`, an unramified Kummer chart of `Γ` with letters and residue degree `f`, coefficients `O`, and a side `S` with its lattice of parameters; natural numbers `c`, `η`, `W`; at each letter `j` a natural number `B_j` and a sign `ε_j`; and a letter `i`. {lean New.Lift.KummerChart.PairingSide.relLength_constantAt_deepConstants_le} {lean New.Lift.KummerChart.IsUnramified}
- Constants and steps back: the constant of a parameter `ξ` at `i` is the part at `i` of `1 ⊗ ξ`; the letter before `i` is the letter one step back. {lean New.Lift.KummerChart.PairingSide.constantAt} {lean New.Lift.KummerChart.Letter.stepBack}
- The hypotheses (as in 7.6.386): at each `j`, `B_j + W + η ≤ (ℓ − 3)c`, `6(c + η + W) < B_j`, `ℓ` divides no nonzero integer within `6(c + η + W)` of `0` or `±B_j`, and the jumps of `S` at `j` lie in `[−η, η]` or in `ε_j [B_j, B_j + W]`. {lean New.Lift.NoMultipleNear} {lean New.Lift.FitsWindows}
- The counts: `n_j` and `r_j` bound `f` times the number of jumps of `S` at `j` in `[−η, η]` and in all, counted with multiplicity. {lean New.Lift.KummerChart.JumpLattice.jumpMultiplicity}
- Deep constants (7.6.357): the deep constants at `i` for a depth are the constants at `i` that lie below a point of the side's extension with no pole (orders `−u` on the line of each jump `u`) whose differences with its translates by the chart's group have orders that depth. {lean New.Lift.KummerChart.PairingSide.deepConstants}
- Raised orders (7.6.173): the raised orders `R(q)` are `q − u` on the line `u` at the level `0` and `−u` above. {lean New.Lift.raisedOrdersAtZero}
- Depth for few low jumps (7.6.359): `R(2c + η)` if `ε_i = 1`, and if `ε_i = −1` the negative-window depth: `B_i + W + c + η` at the level `0`, `W + 1 − u` (plus `2c` if `|u| ≤ η`) at the level `1`, and `−u` above. {lean New.Lift.KummerChart.PairingSide.negativeWindowDepth} {lean New.Lift.KummerChart.PairingSide.fewLowJumpsDepth}
- Lengths: the length of `U` modulo `V` is that of `U/(U ∩ V)`; lengths add along a chain: the length of `U` modulo `V″` is at most that of `U` modulo `V′` plus that of `V′` modulo `V″`. {lean New.relLength} {lean New.Lift.relLength_trans}
- Removing the pole (7.6.375): under the hypotheses and the bound `n_j`, the constants at `i` have length at most `c n_i` modulo the deep constants at `i` for `R(2c + η)`. {lean New.Lift.KummerChart.PairingSide.relLength_constantAt_range_deepConstants_le}
- The negative window (7.6.380): under the hypotheses and the counts, if `ε_i = −1` and `m` is the letter before `i`, the deep constants at `i` for `R(2c + η)` have length at most `(c + 1)n_i + 3(W + 1)r_m + 6c n_m` modulo those for the negative-window depth. {lean New.Lift.KummerChart.PairingSide.relLength_deepConstants_negativeWindowDepth_le}

## Proof
1. Removing the pole gives length at most `c n_i` for the constants at `i` modulo the deep constants for `R(2c + η)`. {lean lines 748-751}
2. Unfold the depth for few low jumps and split on the sign `ε_i`. {lean lines 752-753}
3. If `ε_i = 1`, the depth is `R(2c + η)`, and `c n_i ≤ (2c + 1)n_i + 3(W + 1)r_m + 6c n_m`. {lean lines 754-754}
4. Otherwise `ε_i = −1`, and the negative window adds `(c + 1)n_i + 3(W + 1)r_m + 6c n_m` along the chain. The sum with `c n_i` is the claimed bound. {lean lines 755-757}

## About this proof
The cost of asking for a deep constant at one letter has two parts. Removing the pole, at the price `c n_i` of the low jumps at `i`, always comes first. When the far window at `i` is positive (`ε_i = 1`), that already gives the depth wanted. When it is negative, 7.6.380 pays for the deeper negative-window depth, charging the jumps at the letter before `i` as well. The stated bound is the second case's total, and the first case fits under it. Its user is 7.6.386, which sums this bound over the letters.

## Not opened
- The proofs of 7.6.375 and 7.6.380, and of the length lemma.
- The definitions of the Kummer chart, the side's extension, its points, levels and orders, beyond the words above.
