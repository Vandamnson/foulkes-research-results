# Internal review of the sparse comparison

31 December 2026. Codex checked the arguments in separate readings, including a reading of the reduction with both neighboring proofs and a second reading of the transfer with the final numerical constants. Independent mathematical review and formal verification are pending.

## Support and restriction

* The injective-word differential fills one missing position at a time. Its mixed Laplacian terms cancel except for exchanges with occupied labels. The review checked the Gram bounds, the dimension of the parameter net and the use of codimension in the depth induction. With the additional negative letters, the rank-drop stratum for a loss of $e$ rows has codimension $e(n-p-r+e)$. The full-rank stratum is a vector bundle, so the depth argument still applies.
* Two disjoint sets of test labels for repeated positions force the intended pattern at maximum support. Torsion-freeness is needed to pass from generic evaluation to polynomial coefficients. The degree-one extraction statement now explicitly includes the required total size and lower bound on the first part.
* The slice has the indicated determinant twist and permutation sign. It permits homogeneous representatives after projection away from large profiles. In the reverse direction a repeated insertion increases the maximum by at most one while decreasing support by one. This verifies the bounds used in division and in the final orthogonal projections.

## Transfer

* The source calculation is made after any splitting of the special factor, so it bounds the original contribution from above. The low label after transfer is contained in the original enlarged low label by comultiplication on the donors. The two Pieri computations use stable alphabets before rank specialization.
* The checks included the binary weights, the parity of their shifts, the refined degree identity and the sign of reflection at an odd first part. The number of occupied sites is controlled separately from total negative degree. Labels are summed before encoding, and the used torus multidegrees recover the remaining choices. Among ten choices of marker count at most one can be fixed by reflection.
* The [seven finite checks](README.md) include separate calculations of the two Pieri bounds at small and large special degrees. Each transcript reproduced. The earlier estimates cited in [the proof](Proof.md) were taken as inputs. No unresolved defect was identified in the stated range.

The estimates are asymptotic. The small coefficient in the single bound and the separate size conditions in the earlier estimates make this an impractical route to a numerical onset.
