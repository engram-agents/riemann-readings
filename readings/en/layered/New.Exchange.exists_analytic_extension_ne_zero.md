## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; weights `μ` at the infinite places of `E`; a natural `k` with `k ≤ μ` at every infinite place. {lean New.Exchange.exists_analytic_extension_ne_zero}
- Split tame characters: such a character `𝔠` of weight `μ` has a character `ν` of `[U(1)]` of weight `μ > 0` with a tame part nontrivial exactly on a nonempty finite set `S` of places disjoint from its conjugate. `L^S(z, ν)` is the Euler product of the base change of `ν` at real `z`, outside `S` and its conjugate. {lean New.Exchange.SplitTameChar}
- The completed value: `L♯(z) = |L^S(z, ν)| ∏_{w ∈ S} q_w^(z − 1/2)`, with `q_w` the order of the residue field at `w`; it is used only for `z ≥ 1`. {lean New.Exchange.lSharp}
- The functional equation (Tate's thesis, in absolute values on a real interval): some `C`, positive on `[1, k + 1)` and the same for every character of weight `μ`, has for each split tame character `𝔠` of weight `μ` an analytic `Λ` on real `z > −k`, equal to `L^S(z, ν)` for `z ≥ 1`, with `|Λ(1 − z)| ∏_{w ∈ S} q_w^(1/2 − z) = C(z) L♯(z)` for `1 ≤ z < k + 1`. {lean New.Exchange.exists_analytic_extension_functional_equation}
- No zero on `[1, ∞)`: `L^S(z, ν) ≠ 0` for `z ≥ 1`, because the weight of `ν` is not zero; so `L♯(z) > 0` there. {lean New.Exchange.SplitTameChar.L_ne_zero} {lean New.Exchange.lSharp_pos}

## Proof
1. The functional equation gives `C` and, for `𝔠`, the function `Λ` with its three properties. {lean lines 429-430}
2. This `Λ` is analytic and extends `L^S`. Suppose, for a contradiction, that `j > −k` is an integer with `Λ(j) = 0`; either `j > 0` or `j ≤ 0`. {lean lines 431-432}
3. If `j > 0`, then `j ≥ 1`, so `Λ(j) = L^S(j, ν)`, which is not zero. {lean lines 433-434}
4. If `j ≤ 0`, then `z = 1 − j` lies in `[1, k + 1)`, as `j ≤ 0` and `j > −k`. The functional equation at `z` gives `C(z) L♯(z) = |Λ(j)| ∏ q_w^(j − 1/2) = 0`, yet `C(z) > 0` and `L♯(z) > 0`. {lean lines 435-440}

## About this proof
The analytic extension is the functional equation's; this proof adds only the zeros. On the right, `j ≥ 1`, the extension is the Euler product, which has no zero there. On the left, `−k < j ≤ 0`, the functional equation pairs `j` with `1 − j` in `[1, k + 1)`, where both sides are positive. The lower end `−k` is what keeps `1 − j` below `k + 1`, the range where the functional equation is proved. Its user is 5.3.180, which needs `Λ` nonzero at one such integer to cancel it from a product that is zero.

## Not opened
- The proof of the functional equation (Tate's thesis on a real interval) and of the non-vanishing of `L^S` on `[1, ∞)`.
- The definitions of the Weil data, the base change and its Euler product, beyond the words above.
