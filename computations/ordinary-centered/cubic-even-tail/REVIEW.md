# Internal review

31 December 2026. The verification was by Codex. Independent mathematical review and formal verification are pending.

## Mathematical review

One reader rederived the determinant transformations, nonvanishing evaluations, induction and binary zeros of [the main proof](Proof.md). The same reader developed the extension to equality of the first row and the outer degree. A different reader checked [the extension](Boundary.md) together with its inputs in the main proof and the [earlier cubic constructions](../full-determinant/Cubics.md).

The checks included the following points.

* The bordered determinant carries a minus sign before expressing it using the adjugate. The two determinants of derivatives in the general pair construction include every complementary permutation with its multiplicity. Each of the contributing triples gives $8(h+1)(h+2)$.
* For the boundary construction the complete polynomial after identifying auxiliary variables matters. The transverse degree forces the two differentiated determinants to spend both axial derivatives on the three initial slots. This leaves a pure axial power. The descending order of the heights permits each successive restriction of the auxiliary space, and the remaining order stays at least two whenever the recurrence is used.
* The residual orders zero and one use separate finite calculations. The alternant identity for the exterior algebra on the symmetric square forbids the second boundary family of zeros after removing one full column. The first is excluded by length.
* The first-row hypothesis on the combined classification is essential to the scope of this argument. No assertion is made for first rows below the outer degree.

No unresolved defect was identified in the stated arguments.

## Computation

The three transcripts reproduced exactly. For first part strictly above $m$, 839 labels were checked through $m=13$, of which 395 were independently evaluated by weights. On the boundary the checks cover 488 labels through $m=15$ with exactly 26 zeros. They include 18 initial radial polynomials, 184 further height operations and 1012 binary contractions. The four finite weight counts in the proof were checked directly and by recurrence. See [reproduction instructions](README.md).
