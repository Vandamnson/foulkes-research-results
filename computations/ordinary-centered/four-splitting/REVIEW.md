# Internal review

This is a research draft. The review is internal and the main cohomology argument has no proof assistant verification.

## Points checked

* At twist one the sign from cohomology and the sign from transposing the transverse letters act independently. The quadruples use an exterior power and the triples a symmetric power. Retaining the map between them gives two equations. Vanishing of the individual first-page terms is unnecessary and may fail.
* At twist two the transpose argument permits just one site in line cohomology degree one. In the full section calculation the even-row identity allows more than the determinant rectangles. In particular the ordinary shear kernel for an all-even tail has to be retained. The proof projects the Čech computation only after pairing with the harmonic representative, so the unprojected shorter representative need not satisfy the missing highest weight condition.
* The extra degree-one hypercohomology produces a full strand of relations. In the Hilbert numerator it starts at degree four and ends at degree $s+3$. The resulting two-term expression in (1) starts at $c=3$ as an identity of characters. Continuing it to zero for (6) is a Laurent-polynomial operation. Using the degree-two value of the actual module in its place would give a different calculation.
* The complementary-minor calculation uses the signed exterior series at the pure sites. This is why (9) is an alternating sum over site numbers for the fourth powers, and uses a single site number for the third powers. The two direct checks in the [reproduction instructions](README.md#reproduction) recover the same partner characters.
* The finite-difference proof checks all mixed coefficients, including the residue classes of both parameters on the two cones. The quasipolynomial bound comes from the explicit generating function. Zero sixth differences on a grid alone would not justify extrapolation.
* The comparison includes the boundary where the partner occurs only in the target. In the identity $D_1(r+1)=C_r+C_{r+1}$ one has $C_{r+1}=0$ there. For $v=2$ removal of one $U_2$ is allowed by the strict surplus in (8).

## Scope

The sign of the separate correction for the all-even family is left open in this draft. Likewise Theorem 6 leaves a specified adjacent scalar range. No claim of a failure of ordinary Foulkes follows in either range. The argument invokes earlier comparison drafts and inherits their review status.
