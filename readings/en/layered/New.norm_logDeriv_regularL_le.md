## What this proof uses
- Standing assumptions: a Dirichlet character `χ` mod `q ≥ 1`, a real number `l ≥ 10¹⁰` with `q ≤ e^l`, and a complex number `s` with `re s ≥ 1 − l⁻²⁵` and `|s| ≤ e^l`; if `χ²` is principal, `|𝖿_χ(z)| ≥ 1/l` whenever `|z − 1| ≤ 1/l`. {lean New.norm_logDeriv_regularL_le}
- The regular part: for `re z > 0` away from `z = 1`, `𝖿_χ(z)` is `L(z, χ)`, times `(z − 1)/z` if `χ` is principal, and `𝖿_χ` is differentiable at every `z` with `re z > 0`. {lean New.regularL} {lean New.differentiableAt_regularL}
- Cauchy's estimate (`norm_deriv_regularL_le`): if `l ≥ 10¹⁰` and `q ≤ e^l`, then `|𝖿_χ′(z)| ≤ 2 l³` for `re z ≥ 1 − 1/(2l)` and `|z| ≤ 2 e^l`. {lean New.norm_deriv_regularL_le}
- A lower bound right of the line (`div_pow_le_norm_regularL`): under the standing assumptions on `χ`, `l` and `q`, `|𝖿_χ(z)| ≥ 12/l²²` for `re z ≥ 1 + l⁻²⁵` and `|z| ≤ 3 e^l/2`. {lean New.div_pow_le_norm_regularL}
- Mean value inequality: if a function is differentiable on a convex set with derivative of size at most `K` there, its values at two points of the set differ by at most `K` times their distance. {lean Convex.norm_image_sub_le_of_norm_deriv_le}

## Proof
1. Let `η = l⁻²⁵`. As `l ≥ 10¹⁰`, `η ≤ 1/(6l)`, and `e^l ≥ l + 1`. {lean lines 116-126}
2. Every `z` within `2η` of `s` has `re z ≥ 1 − 3η ≥ 1 − 1/(2l)` and `|z| ≤ e^l + 2η ≤ 2 e^l`, so by Cauchy's estimate `|𝖿_χ′(z)| ≤ 2 l³` on that disc. {lean lines 127-133}
3. Let `v = s + 2η`, on the edge of the disc. The disc is convex and `𝖿_χ` is differentiable on it, so the mean value inequality gives `|𝖿_χ(v) − 𝖿_χ(s)| ≤ 2 l³ · 2η = 4/l²²`. {lean lines 134-145}
4. Now `re v = re s + 2η ≥ 1 + η` and `|v| ≤ e^l + 2η ≤ 3 e^l/2`, so the lower bound gives `|𝖿_χ(v)| ≥ 12/l²²`, hence `|𝖿_χ(s)| ≥ 12/l²² − 4/l²² = 8/l²²`. {lean lines 146-150}
5. So `𝖿_χ(s) ≠ 0`, and `|𝖿_χ′(s)/𝖿_χ(s)| ≤ 2 l³ / (8/l²²) = l²⁵/4 ≤ l²⁵`. {lean lines 151-155}

## About this proof
This bounds the logarithmic derivative of `𝖿_χ` just left of the line `re s = 1`, where the lower bound `12/l²²` right of the line does not reach. The derivative is at most `2 l³` on a small disc around `s`, so stepping right by `2η` to a point where `|𝖿_χ| ≥ 12/l²²` changes `𝖿_χ` by at most a third of that; `|𝖿_χ(s)|` stays above `8/l²²`, and dividing the derivative bound by it gives `l²⁵/4`. Its user, `New.norm_logDeriv_entireL_le`, passes from `𝖿_χ` to `entireL χ`, which differs from it by the factor `z` when `χ` is principal.

## Not opened
- The proofs of Cauchy's estimate, the lower bound right of the line, and the differentiability of `𝖿_χ`.
- The definition of `L(s, χ)` and its continuation, beyond the words above.
