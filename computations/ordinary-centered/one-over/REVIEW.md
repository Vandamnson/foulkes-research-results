# Internal review

This is an AI-assisted research draft. The reduction and the kernel calculations were checked internally, with separate computations of the finite boundary. Independent mathematical review and formal verification remain pending.

## Model and sign conventions

The cap in the centered model is an upper bound for a single-site dilation weight. The rectangular complement changes each such weight to its complement and twists the site character by the sign to power $q$. In the Koszul calculation it is important to distinguish the possible last-column term at the minimum degree from first cohomology one degree later. The target and source labels have length less than their respective site counts, so the former term does not obstruct the lifting used in Section D.

Under odd evaluation the derivative markers commute and the site parity changes by $q$. The highest vectors in the coupled terms have the prescribed weight because each insertion supplies one determinant. The integration in the top variable supplies only the part seen by its derivative. The other copies are placed in the kernel of that derivative.

## Even and odd widths

* Before discarding any term one must take the least **combined** number of doubleton sites from a template and its coefficient. Individual site-size projections are natural, so the coefficient projections retain the highest-vector property.
* In the even case the largest marked sizes separate the first families. When fewer sites remain, setting the three-form to zero off a subspace and using distinct exterior coordinates on the complement extracts the indicated restrictions. The proof counts only small sites and markers when bounding their support. Larger site variables are left free.
* The last even-width map drops rank on the coefficient space. Its kernel vector is primitive in the polynomial ring of the commuting triples, and exterior coefficients can be treated separately over that ring. After extracting it the residual highest vector would have first weight zero on a nonempty site of positive degree.
* In the odd case omitting the first Pfaffian coordinate still leaves a primitive vector. For each matrix entry at least one of its two endpoints differs from the first index. Site count prevents the indicated polynomial multiples from having the required first weight.

## Closing the finite boundary

The number of parts must equal $a$ for the last coordinate of the transposed complement to be zero. The proof also needs $\lambda_2>\lambda_3$ for its first coordinate to be $a-2$. Section 8 retains both hypotheses. At final part one the deficit formula there leaves precisely two boundary shapes. The mixed calculation uses the equal-weight space after dualization and the even determinant twist, preserving site symmetry. The shift $b$ used for the mixed character itself may be odd, in which case an exterior power is necessary.

The [checks](README.md) distinguish the two calculations for all 36 boundary comparisons from direct ordinary Newton sums at smaller ranks. Both boundary calculations use the same mixed identity. The checks on exterior forms verify local steps and cannot verify the full argument.
