## What this proof uses
- Standing assumptions: a prime `ℓ`, a group `Γ` over `Gal(ℚ̄_ℓ/ℚ_ℓ)`, a Kummer chart of `Γ` with letters `i` and group `Γ′`, a ring of coefficients `O` and a side `S` over `O`. {lean New.Lift.KummerChart.PairingSide.exists_isOperatorOfCost_and_mem_deepElements} {lean New.Lift.KummerChart.PairingSide} {lean New.Lift.KummerChart.Letter.stepBack}
- Deep elements: a vector `y` of the localized Kisin module of the extension is deep for orders `o` at the letter `i` if it lies over a constant at `i` and is fixed by `Γ′` modulo the vectors with orders `o` at `i`. {lean New.Lift.KummerChart.PairingSide.deepElements}
- Operators of cost `e`, a natural number: additive maps `A` of the localized Kisin module such that, for every letter `i`, orders `o` and `y` deep for `o` at `i`, the vector `A y − ℓ^e y` lies over `0` and has orders `o` at `i`. {lean New.Lift.KummerChart.PairingSide.IsOperatorOfCost}
- The cost of a step `(a, m)`, with `a ≥ 0` a level and `m` an integer: `v_ℓ(m)` (with `v_ℓ(0) = 0`), plus a bound for the different of the chart, plus `3a`. {lean New.Lift.KummerChart.cost}
- Lowering orders (7.6.33): a vector with orders `o` at `i` also has orders `o′` at `i` if `o′(a, u) ≤ o(a, u)` for every level `a` and every jump `u` at the letter `a` steps before `i`. {lean New.Lift.KummerChart.JumpLattice.mem_withOrders_of_le}
- Raising orders (7.6.32): a vector `z` with orders `o` at `i` has orders `o′` at `i` if, for each level `a` and jump `u` at the letter `a` steps before `i` with `o(a, u) < o′(a, u)`, every form `μ` of type `u` there has `μ(φ^(−a) z)` in `Fil^(o′(a, u))`, a step of the filtration `Fil` of `B_dR`. {lean New.Lift.KummerChart.JumpLattice.mem_withOrders_of_mem_hodgeFil}
- Depth is kept (7.6.208): an operator of any cost sends a vector deep for `o` at `i` to a vector deep for `o` at `i`. {lean New.Lift.KummerChart.PairingSide.IsOperatorOfCost.mem_deepElements}
- Costs add (7.6.209): if `B` has cost `e′` and `A` has cost `e`, then `B ∘ A` has cost `e′ + e`. {lean New.Lift.KummerChart.PairingSide.IsOperatorOfCost.comp}
- One step (7.6.221): for a level `a` and an integer `m` there is an operator `B` of the cost of `(a, m)` such that, for every `y` and every invariant form `μ` of the extension, if `μ(φ^(−a)(g y − y))` lies in `Fil^m` for all `g ∈ Γ′`, then `μ(φ^(−a)(g B y − B y))` lies in `Fil^(m+1)` for all `g ∈ Γ′`. {lean New.Lift.KummerChart.PairingSide.exists_isOperatorOfCost_mem_hodgeFil_succ}

## Proof
1. Induct on the finite set `I` of steps, adding at each stage a step `(a, m)` not yet in `I` whose `m` is at least that of every step already in `I`. {lean lines 694-696}
2. For `I` empty, `A` is the identity, of cost `0`. No step lies in `I`, so `o′(a, u) ≤ o(a, u)` at every jump `u` at the letter `a` steps before `i`, and the vectors `g y − y` (`g ∈ Γ′`) have orders `o`, so `o′` (7.6.33); as `y` still lies over a constant, it is deep for `o′`. {lean lines 697-701}
3. For `I` with `(a, m)` added, the operator is `B ∘ A`. {lean lines 702-725}
   1. Let `A` be the operator for `I` and `B` the operator of 7.6.221 for `(a, m)`; then `B ∘ A` has the cost of `(a, m)` plus that of `I` (7.6.209). {lean lines 702-706}
   2. Let `o″` agree with `o′`, except that `o″(a, u) = m` wherever `o′(a, u) = m + 1`. {lean lines 707-708}
   3. Let `o(a′, u) ≤ m′ < o″(a′, u)` at a jump `u` at the letter `a′` steps before `i`; as `o″ ≤ o′`, the hypothesis on `o′` puts `(a′, m′)` in `I` with `(a, m)` added. {lean lines 709-711}
   4. If it were `(a, m)`, then `m < o″(a, u)` rules out `o′(a, u) = m + 1`, so `o′(a, u) > m + 1`; as `o(a, u) ≤ m + 1`, the hypothesis puts `(a, m + 1)` in `I` with `(a, m)` added, hence in `I`, beyond `m`, which step 1 rules out. So it is not `(a, m)` and lies in `I`. {lean lines 712-716}
   5. So `I` covers the passage from `o` to `o″`, `A y` is deep for `o″`, and `B(A y)` is deep for `o″` by 7.6.208. {lean lines 717-719}
   6. By 7.6.32 it remains to raise `o″` to `o′` where they differ: at the level `a` on the jumps `u` with `o′(a, u) = m + 1`. {lean lines 720-722}
   7. There each form `μ` of type `u` is a form of the extension, and `μ(φ^(−a)(g(A y) − A y))` lies in `Fil^m` for all `g ∈ Γ′`, as `A y` is deep for `o″`. So 7.6.221 puts `μ(φ^(−a)(g B(A y) − B(A y)))` in `Fil^(m+1)`, so `B(A y)` is deep for `o′`. {lean lines 723-725}

## About this proof
This is how depth is bought. Each step `(a, m)` raises by one, at the level `a`, the step of `Fil` that the values of the differences `g y − y` are known to lie in, at the price of a factor `ℓ` to the power of its cost. The operators for the steps compose and their costs add; taking the step with the largest `m` last lets the rest of `I` cover the orders lowered by one. Its users are 7.6.223, 7.6.363 and 7.6.365.

## Not opened
- The proofs of 7.6.32, 7.6.33, 7.6.208, 7.6.209 and 7.6.221.
- The definitions of the Kummer chart, its letters and jumps, the localized Kisin module of the extension, orders, forms and their types, `φ` and the filtration of `B_dR`, beyond the words above.
