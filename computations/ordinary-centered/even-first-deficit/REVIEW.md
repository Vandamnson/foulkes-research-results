# Internal review of the even-height argument

These checks were made by Codex in separate research and review passes. Independent mathematical review and formal verification are pending.

## A correction to the first projection

In the original argument the lower highest vector for the missing type was obtained by substituting the extra letter into the first row of a highest polynomial. This operation can fail to preserve the lower highest equations. For example substituting one copy of $t$ for $y_1$ in $\det(y_1,y_2)$ gives $\det(t,y_2)$, on which raising $y_2$ to $y_1$ gives a nonzero polynomial.

The multiplicity bound needs only horizontal Pieri. For the stronger support assertion [Support](Support.md) now uses the unique restriction path along the top row. The maximum-capacity argument uses the content of the last box restored and a largest-norm choice among projections at that capacity. This was checked separately. The proof does not use the earlier substitution.

## Other points reviewed

* In [Positive](Positive.md), the mean cutoff has two limiting cases. Removing the determinant in the dependence ideal costs exactly its power. The case $n=2$ uses the site character at $a=6$. In the missing-letter calculation, the singletons can be removed by translation since the all-first-letters variable is even and polynomial. The simultaneous symmetrization has two nonzero diagonal blocks. The skew calculation includes the special three-index case. At the repeated tag the alternating exchange on marker slots and the exchange of two tail letters give the same sign, accounting for the symmetry of the mixed derivatives. The off-slice step precedes the exchange with an all-first-letters marker.
* In [Three](Three.md), all derivative tests use directions tangent to the centered hyperplane. The count at a displaced distinguished position uses the explicit bound on its total tag incidences. Choosing a maximum exponent isolates a surviving coefficient after subtracting the compensating direction. The argument with fewer tags uses the separate fifth derivative estimate.
* In [Mixed](Mixed.md), the type bound excludes omitted disjoint-placement patterns on $a-4$ labels. Cofactors preserve the older copy when an anchor is added. After eliminating the incidence equations, the two pairs of free coordinates and the remaining centered coefficients separate. The exponent and trace calculations were checked again after this specialization.
* The programs for the finite ranges compare a centered upper bound with an actual intermediate multiplicity. The two third-letter cases at $L=0$ need the three-letter extraction. The remaining large calculation uses a digit base larger than $(2n)^d$ at every extraction. Both sets of outputs were reproduced in separate runs. The packaged logs omit cache statistics and trailing spaces.

The proof depends on the earlier comparison and lifting results it cites. This internal review did not independently reprove all of those results. The unrestricted conjecture remains open here.
