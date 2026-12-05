## What this proof uses
- Standing assumptions: a modulus `N ≥ 1`, a Dirichlet character `χ` mod `N`, a real number `l ≥ 10¹⁰` with `N ≤ e^l`, and a complex number `s` with `re s ≥ 1 − l⁻²⁵` and `|s| ≤ e^l`; if `χ²` is principal, `|𝖿_χ(z)| ≥ 1/l` whenever `|z − 1| ≤ 1/l`. {lean New.norm_logDeriv_entireL_le}
- Entire `L`-functions: `entireL χ` is the function `z ↦ L(z, χ)` when `χ` is not principal, and the continuation of `(z − 1) L(z, χ)` when it is; it is analytic at every point. {lean New.entireL} {lean New.analyticAt_entireL}
- The regular part: `𝖿_χ(z)` is `entireL χ (z)` divided by `z` if `χ` is principal and by `1` otherwise, so away from `z = 1` it is `L(z, χ)`, times `(z − 1)/z` if `χ` is principal. {lean New.regularL}
- Logarithmic derivatives: the logarithmic derivative of a function at `s` is its derivative there divided by its value; for a quotient of two functions differentiable at `s` and nonzero there, it is that of the numerator minus that of the denominator.
- The bound for the regular part (`norm_logDeriv_regularL_le`): under the standing assumptions, `𝖿_χ(s) ≠ 0` and `|𝖿_χ′(s)/𝖿_χ(s)| ≤ l²⁵`. {lean New.norm_logDeriv_regularL_le}

## Proof
1. Since `l ≥ 10¹⁰`, `l²⁵ ≥ l ≥ 2`. {lean lines 168-169}
2. By the bound for the regular part, `𝖿_χ(s) ≠ 0` and `|𝖿_χ′(s)/𝖿_χ(s)| ≤ l²⁵`. {lean lines 170-170}
3. Let `u(z)` be `z` if `χ` is principal and `1` otherwise, so that `𝖿_χ = entireL χ / u`; as `𝖿_χ(s) ≠ 0`, both `entireL χ (s)` and `u(s)` are nonzero, and `u` is differentiable at `s`. {lean lines 171-177}
4. So the logarithmic derivative of `entireL χ` at `s` is that of `𝖿_χ` plus that of `u`. {lean lines 178-182}
5. The logarithmic derivative of `u` at `s` has norm at most `2`: it is `0` if `χ` is not principal, and `1/s` if it is, where `|s| ≥ re s ≥ 1 − l⁻²⁵ ≥ 1/2`. {lean lines 183-188}
6. So `entireL χ (s) ≠ 0`, and its logarithmic derivative has norm at most `l²⁵ + 2 ≤ 2 l²⁵`. {lean lines 189-191}

## About this proof
The work is in the bound for the regular part `𝖿_χ`, which divides the factor `z` back out of `entireL χ` when `χ` is principal so that the function keeps the size of `L(z, χ)` for large `|z|`. This lemma transfers that bound to `entireL χ` itself: the two differ by the factor `z` or `1`, whose logarithmic derivative at `s`, `1/s` or `0`, costs at most `2` in the region, and the bound doubles to absorb it. Its users, `eventually_norm_logDeriv_entireL_le` and `eventually_norm_logDeriv_entireL_le_near_one`, need the logarithmic derivative of `entireL χ` itself.

## Not opened
- The proofs of the bound for the regular part and of the analyticity of `entireL χ`.
- The definitions of `L(z, χ)` and its continuation, beyond the words above.
