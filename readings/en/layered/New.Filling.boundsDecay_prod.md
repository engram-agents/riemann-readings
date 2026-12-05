## What this proof uses
- Standing assumptions: an admissible filling `S` (4.4.64) over a CM field `E`, with shape integers `ϱ ≥ 10⁵`, `n = ϱ + 1` and `k`, the number `b ≥ 1000`, the level `M` and a prime `N`; a finite set `T` of finite places, `O` the integers of the completions at `T`, and `f` the number of infinite places. {lean New.Filling.boundsDecay_prod} {lean New.Filling.IsAdmissible}
- Scales (4.4.15, 4.4.20, 4.4.28, 4.6.93): `m_v = M Φ_v(ϖ)/(2πi)` is real, with `Φ_v` the CM type's embedding and `ϖ` the generator of the different, and `1 ≤ |m_v| ≤ b²³`; `frameScaleSq(v, j) = m_v^(2(ϱ−j))/N` is positive and at most `|m_v|^(2ϱ)/N`. {lean New.Filling.realM} {lean New.Filling.frameScaleSq} {lean New.Filling.frameScaleSq_pos} {lean New.Filling.frameScaleSq_le_realM_pow}
- Decay pieces (4.6.1, 4.6.55, 4.6.56, 4.3.58): `dampedPower_k(r) = r^k min(1, r)⁶`; at `ξ` at `T`, `frequencyDecay(ξ) = [O : ξO]^((k−n⁷)/2) / [O : O ∩ ξ⁻¹O]³ · b^(n⁹ f)`; `[O : ξO]` is the generalised index; `ratPoint` reads `y ∈ E` with scales `l_v` as `l_v Φ_v(y)` at each infinite `v` and its image at `T`; `Θ` is the shape's scaled volume ratio. {lean New.dampedPower} {lean New.Filling.frequencyDecay} {lean New.Filling.ratPoint} {lean New.Shape.scaledVolumeRatio}
- Decay bounds (4.6.77): `BoundsDecay Δ ε` says that for every `j ∈ ℕ` and every `c` with `‖c_v‖⁻¹ ≤ |m_v|/M` at each infinite place `v`, the sum of `Δ` over any finite set of nonzero frequencies integral off `T`, at the scales `c_v / frameScaleSq(v, j)`, is at most `ε`. {lean New.Filling.BoundsDecay}
- The constant (4.6.95): `decayConst = ∏_v Θ (|m_v|^(2ϱ+1)/(MN))^(k−n⁷)`. {lean New.Filling.decayConst}
- Sums over frequencies (4.6.59): for a finite set `X` of nonzero elements of `E` integral off `T`, and `‖c_v‖⁻¹ ≤ |ℓ_v| ≤ B` with `1 ≤ B` at each infinite place, `Σ_{y∈X} ∏_v dampedPower_k(‖c_v Φ_v(y)‖⁻¹) · [O : yO]^(k/2) / [O : O ∩ y⁻¹O]³ ≤ ∏_v |ℓ_v|^k (bB²)³`. {lean New.Filling.sum_frequencies_le}

## Proof
1. Fix `j ∈ ℕ`, scales `c` with `‖c_v‖⁻¹ ≤ |m_v|/M`, and a set `X` as in the decay bound. Put `ℓ_v = m_v^(2ϱ+1)/(MN)` and `B = (b²³)^(2ϱ+1)`. {lean lines 824-832}
2. The new scales satisfy `‖c_v / frameScaleSq(v, j)‖⁻¹ = ‖c_v‖⁻¹ frameScaleSq(v, j) ≤ (|m_v|/M)(|m_v|^(2ϱ)/N) = |ℓ_v|`. {lean lines 833-839}
3. And `|ℓ_v| ≤ |m_v|^(2ϱ+1) ≤ B`, as `MN ≥ 1` and `|m_v| ≤ b²³`. {lean lines 840-841}
4. `(bB²)³ = b^(3 + 138(2ϱ+1)) ≤ b^(n⁹)`, comparing exponents with `b ≥ 1`, `n = ϱ + 1`, `n² ≤ n⁹` and `ϱ ≥ 10⁵`. {lean lines 842-847}
5. Theorem 4.6.59, with `k − n⁷` for `k`, the scales `c_v / frameScaleSq(v, j)` and `1 ≤ B` (as `b ≥ 1`), bounds the sum of the frequency parts by `∏_v |ℓ_v|^(k−n⁷) (bB²)³`, so by step 4 by `∏_v (|ℓ_v|^(k−n⁷) b^(n⁹))`. {lean lines 848-852}
6. The summand of the decay bound is `∏_v Θ b^(2000 n⁹)` times that frequency part times `b^(n⁹ f)`. Taking these constants out, the sum is at most `∏_v Θ |ℓ_v|^(k−n⁷) · b^(2000 n⁹ f + n⁹ f + n⁹ f) = decayConst · b^(2002 n⁹ f)`. {lean lines 853-857}

## About this proof
This lemma gives the decay bound that the global sieve (4.6.112) needs, for the decay that combines the band limits at the infinite places with `frequencyDecay` at `T`. The point is uniformity in `j`: `frameScaleSq(v, j) ≤ |m_v|^(2ϱ)/N` for every `j`, so one number `ℓ_v` bounds the inverse scales at all entries, and `|ℓ_v| ≤ B` with `B` depending only on `b` and `ϱ`. Theorem 4.6.59 then costs a factor `(bB²)³` at each infinite place, which the exponent `n⁹` absorbs; the remaining powers of `|ℓ_v|` are what `decayConst` collects.

## Not opened
- The proof of Theorem 4.6.59 (the sum over frequencies).
