## What this proof uses
- Standing assumptions: a CM field `E` with Weil data; a prime `𝔑`; `D` the data of two consecutive lifts `V → V′ → V″` of hermitian spaces, graded at the level `𝔑` on `X₊ = X ⊕ Unit`, `X′₊` and some `μ`, identifying the part of grade zero of `V⁻ ⊕ V″` with `X₊⁻ ⊕ X″₊` plus hyperbolic planes, where `V⁻ = −V` is `V` with its form negated. {lean New.Seesaw.DoubleLiftData.exists_zeroTermFin_splitting_vacElem_eq_sum} {lean New.Seesaw.DoubleLiftData} {lean New.Seesaw.flipSum}
- Parameters: `X`, `X′`, `X″` and `μ` are finite, `X′₊ = X′ ⊕ Unit` and `X″₊ = X″ ⊕ Unit`; `𝔞` is a finite idele, and `u`, `u′` are unitary finite adeles. {lean New.Grading.SpansLattice}
- The level above `𝔑`: `P` holds one place of each conjugate pair above `𝔑`, unramified of degree one, and `𝔑 = π π̄` for a finite idele `π` that is a uniformiser at the places of `P` and a unit elsewhere. {lean New.IsSplitLevel} {lean New.Seesaw.IsSplitSquarefree}
- Scaling factors: each row factor `ϰ_b` is `1` or `δ`, with `δ δ̄ = 1` and `δ = 1` above `𝔑`; `𝔟` is integral and a unit above `𝔑`, and `𝔟̄ ϰ_b` is integral, as is `𝔟 ϰ_b` on the rows of `X₊⁻`. {lean New.Seesaw.IsScalingAtM}
- The two hypotheses: the point of `V′` spans the lattice of the graded basis for `𝔞`, `π`, `u′`; and every neighbour vector, a solution of the gluing congruences for `π` and `δ`, lifts with `u` and `ϰ` into the lattice of `V⁻ ⊕ V″`. {lean New.Grading.SpansLattice} {lean New.Seesaw.DoubleLiftData.LiftsNeighbours}
- The neighbour lattice: the image of the standard lattice of `Hom(X′₊, X₊⁻ ⊕ X″₊)` under the unitary `latticeUnitary`. {lean New.Seesaw.neighbourLattice}
- The representatives: for `𝔯 = (y, 𝔱)`, with residues `y : X′₊ → P → ℤ/𝔑` and a class `𝔱` of the vectors of the neighbour lattice that vanish above `𝔑`, modulo integral points, `neighbourCosetRep` is the translation of `y` plus the chosen representative of `𝔱`; there are finitely many classes `𝔱`, as the integral points have finite index. {lean New.Seesaw.neighbourCosetRep} {lean New.Seesaw.AwayLatticeQuotient}
- The lattice of the splitting (3.3.289): under the hypotheses above, the lattice `zeroTermLattice` of the splitting of `D` is the neighbour lattice. {lean New.Seesaw.DoubleLiftData.zeroTermLattice_splitting_eq} {lean New.Seesaw.zeroTermLattice} {lean New.Seesaw.DoubleLiftData.splitting}
- The representatives lie in the lattice (3.3.255): each `neighbourCosetRep 𝔯` lies in the neighbour lattice. {lean New.Seesaw.neighbourCosetRep_mem_neighbourLattice}
- They represent it (3.3.256): each vector of the neighbour lattice differs by an integral vector from `neighbourCosetRep 𝔯` for exactly one `𝔯`. {lean New.Seesaw.existsUnique_sub_neighbourCosetRep_mem}
- The constant term of a vacuum (3.3.130): for a splitting of a space over a smaller one and a finite family of vectors of its lattice `zeroTermLattice` that meets each class modulo the integral vectors exactly once, the finite constant term `zeroTermFin` sends the space's vacuum to a nonzero multiple of the sum of the finite Heisenberg translates of the smaller one's vacuum by the family. {lean New.Seesaw.exists_zeroTermFin_vacElem_eq_sum} {lean New.Seesaw.zeroTermFin}

## Proof
1. By 3.3.289, the lattice of the splitting of `D` is the neighbour lattice. {lean lines 572-573}
2. Apply 3.3.130 to the splitting of `D` with the family `neighbourCosetRep 𝔯`: by step 1 and 3.3.255 each lies in the lattice, and by step 1 and 3.3.256 they meet each class modulo the integral vectors exactly once. {lean lines 574-576}

## About this proof
This lemma (3.3.296) computes the finite constant term of the vacuum of `Hom(V′, V⁻ ⊕ V″)` along the splitting of a double lift, up to a nonzero constant. The general statement 3.3.130 does this for any splitting, in terms of representatives of its lattice modulo its integral points; this lemma combines it with the identification of that lattice with the neighbour lattice (3.3.289), whose explicit representatives `neighbourCosetRep` are the residues at `P` together with the classes away from `𝔑`. Its user, the admissibility of the finite evaluation (3.3.297), works from this explicit sum.

## Not opened
- The proofs of 3.3.130, 3.3.255, 3.3.256 and 3.3.289.
- The definitions of the graded spaces, the splitting, the finite constant term, the Heisenberg action and the neighbour unitary, beyond the words above.
- The congruences of `IsNeighbourVector`, and the definitions of `gradedLatticeBasis` and `liftVector`.
