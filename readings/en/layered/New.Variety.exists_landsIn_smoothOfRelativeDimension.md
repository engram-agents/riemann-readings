## What this proof uses
- Standing assumptions: a map of schemes `s : X → Spec R`, locally of finite type, with `R` a normal domain; `m ∈ ℕ`; complex points `φ(w)` of `X` for `w ∈ ℂ^m`, and `w₀ ∈ ℂ^m`; an arc, a point of `X` with values in a valuation subring `V` of `ℂ`; a local map `ϑ : V → k` to a field `k`, and `t` the `k`-point of `X` it gives at the closed point of the arc. {lean New.Variety.exists_landsIn_smoothOfRelativeDimension}
- Its conditions: (i) the arc extends `φ(w₀)`; (ii) all `φ(w)` lie over one injective ring map `R → ℂ`; (iii) `φ(w₀)` specialises to `φ(w)` for `w` near `w₀`; (iv) `φ` is a holomorphic immersion at `w₀`. {lean New.Variety.exists_landsIn_smoothOfRelativeDimension}
- Its tangent condition (v): every deformation of `t` over `k ⊕ L*`, for a `k`-vector space `L`, constant over `Spec R`, whose pull-back to `k[ε]` along `l ∈ L` is constant only for `l = 0`, has `finrank_k L ≤ m`. {lean New.Variety.exists_landsIn_smoothOfRelativeDimension}
- Affine charts: a point of `X` with values in a local ring lands in some affine open of `X`. {lean New.exists_isAffineOpen_landsIn}
- Points in open images: a point lands in the image of an open immersion `Spec B → X` exactly when it factors through it, and a point landing in an open still lands in it after any map into its source. {lean New.landsIn_opensRange} {lean New.LandsIn.comp}
- Values at chart points: at the point of an affine open `W` given by a ring map from its ring of functions, a function on `W` takes the value of its image under that map. {lean New.PointFn.ofSection_map_fromSpec}
- Cotangent bound: for a monomorphism `Spec B → X` over `Spec R` and the `k`-point given by `B → k`, the tangent condition at that point bounds the dimension of `k ⊗_B Ω_{B/R}` by `m`. {lean New.Variety.finrank_cotangent_le}
- Spanning differentials: if `B` is of finite type over `R` and `k ⊗_B Ω_{B/R}` has dimension at most `m` at a `k`-point, the differentials of some `m` elements of `B` span it. {lean New.Variety.exists_span_differentials}
- Unramified over a polynomial ring: if `B` is of finite type over an `R`-algebra `A` and the differentials of elements from `A` span `k ⊗_B Ω_{B/R}` at a `k`-point, then `B` is unramified over `A` at that point. {lean New.Variety.isUnramifiedAt_of_span_differentials}
- Standard étale surjections (Mathlib): if `B` is of finite type over `A` and unramified over `A` at a prime, then for some `f` outside the prime, `B[1/f]` is a quotient of a standard étale `A`-algebra. {lean Algebra.IsUnramifiedAt.exists_hasStandardEtaleSurjectionOn}
- Polynomials vanish: let `A = R[X_1, …, X_m]` act on the functions on an affine chart `W` by `X_i ↦ z_i`, with `R` acting through `s`, these functions with `f` inverted being formally unramified over `A`, and let (ii) and (iv) hold, with `φ(w₀)` in `W` where `f` is invertible and specialising to `φ(w)` near `w₀`. If `Q(z)` vanishes at `φ(w₀)`, then `Q = 0`. {lean New.Variety.eq_zero_of_ofSection_eq_zero}
- Normality: for `A = R[X_1, …, X_m]`, `R` a normal domain, and `S` a quotient of a standard étale `A`-algebra with a map to a domain `V`, compatible with `A`, in which `A` embeds, `S` with some `g` inverted is standard smooth of relative dimension `m` over `R`, and `g` maps to a unit of `V`. {lean New.Variety.exists_isStandardSmoothOfRelativeDimension_away}
- Smooth opens: if `Spec B → X` is an open immersion over `Spec R`, `B` with `g` inverted is standard smooth of relative dimension `m` over `R`, and a ring map `B → V` sends `g` to a unit, then the point it gives lands in an open of `X` that is smooth of relative dimension `m` over `Spec R`. {lean New.Variety.exists_smooth_open_of_standardSmooth_away}

## Proof
1. The arc has values in the local ring `V`, so by affine charts it lands in an affine open `W` of `X`; write `B` for the ring of functions on `W`. {lean lines 400-404}
2. On `W`, `s` is given by a ring map `ρ : R → B`, of finite type as `s` is locally of finite type, and the arc by a ring map `α : B → V`. So `t` is given by `ϑ ∘ α : B → k`. {lean lines 405-412}
3. By the cotangent bound for the chart and (v), `k ⊗_B Ω_{B/R}` has dimension at most `m` at `t`. {lean lines 413-418}
4. By spanning differentials, the differentials of some `z_1, …, z_m ∈ B` span it. {lean lines 419-423}
   1. Let `A = R[X_1, …, X_m]` act on `B` by `X_i ↦ z_i`. `B` is of finite type over `A`, as it is over `R`, and by unramified over a polynomial ring it is unramified over `A` at `t`. {lean lines 424-430}
   2. So by standard étale surjections some `B[1/f]`, with `f` nonzero at `t`, is a quotient of a standard étale `A`-algebra. {lean lines 431-433}
   3. As `ϑ` is local and `ϑ(α(f)) ≠ 0`, `α(f)` is a unit of `V`, so `α` factors through `β : B[1/f] → V`, and `φ(w₀)` lands in `W` where `f` is invertible. As a quotient of a standard étale algebra, `B[1/f]` is formally unramified over `A`. {lean lines 434-443}
5. `A` embeds in `V`: if `Q ∈ A` maps to `0` in `V`, then by values at chart points `Q(z)` vanishes at the arc, so at `φ(w₀)` by (i), and `Q = 0` by polynomials vanish, with (ii), (iii) and (iv). {lean lines 444-453}
6. By normality for `S = B[1/f]` and `β`, some `B[1/f][1/g]`, with `β(g)` a unit, is standard smooth of relative dimension `m` over `R`. {lean lines 454-457}
7. The chart `Spec B[1/f] → X` is an open immersion over `Spec R`, so by smooth opens the arc lands in an open `U` of `X` on which `s` is smooth of relative dimension `m`. {lean lines 458-462}

## About this proof
This is a smoothness criterion: a scheme over a normal domain is smooth along an arc when its tangent spaces at the arc's closed point are no bigger than a family of complex points that is an immersion. The tangent bound gives `m` functions whose differentials span, so the scheme is unramified over affine `m`-space there. The family shows that these functions satisfy no polynomial relation, so the map to affine space is dominant, and normality of the base makes it étale near the arc. Its user `exists_smooth_near_arc` applies it to the theta closure.

## Not opened
- The proofs of the cotangent bound, spanning differentials, unramified over a polynomial ring, polynomials vanish, normality and smooth opens.
- The definitions of a holomorphic immersion, specialisation, and standard étale and standard smooth algebras.
