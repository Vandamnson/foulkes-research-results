# Internal review

This is an internally reviewed AI research draft. The central argument and its rank-one application were developed and checked across several AI workers. No external mathematical review or formal verification is claimed.

## Central operators

* The determinant is in column order. The exterior-variable calculation determines the shift direction. The sum of the local operators is central by comparing coefficients in a rising-factorial basis. The separate operators are central only for their respective subgroups.
* The two eigenvalue equations give the cubic and quartic constraints together. A fourth-order comparison alone is insufficient. The use of intervals removes a restriction on the numbers of positive and negative entries in an earlier argument. At a change of sign the interval endpoints really are separated, even after indices of zero difference are deleted.
* The local equations hold before applying a product of tests. An untouched factor intertwines the relevant generators only after the two determinant twists are matched. The linear map out of the representation has no assumed equivariance.
* The proof uses the [disjoint-shear classification](../two-color-transfer/Proof.md#3-symmetric-equal-weight-vectors-killed-by-disjoint-shears). For the restriction to a set of size three or four it is the zero in the penultimate shifted factor that kills the local determinant.

## Rank one

* In Section 5.1 the swap character and old vacancy degree have the same parity. This is the reason that a square of a transfer can be reduced to a single transfer on the disjoint pair. The earlier odd-width proof has a different conclusion at this point.
* The four cofactor choices have order twelve. In the smaller profiles of (10), the two-split equation is applied before the shifts, where enough positions still carry a double. The selected protecting factor must avoid all four indices.
* In Section 8 the first maximization is over all viable profiles with at least the required number of heavy entries. This distinction matters when shifting from a double. The order is extended only after maximizing the two statistics.
* At order 22 the exceptional list with three triples and one double requires the negative swap equation. Its polarization is used first on components with no last-row letter in the two slots. Varying the triple then leaves only the possible last-row letter at the unique double, which the same equation excludes.
* The large-support bounds leave at most 23 positions in each forced graph, so the graphs fit when the width is at least 24. The later cases use the preceding exclusions in order. The review caught a missing commutator subsection during assembly. It has been restored and checked.

The earlier result at $\lambda_{a-1}\ge b$ supplies both the multiplicity of the exception and the exchange repair in the cokernel. This draft gives no classification for arbitrary smaller penultimate rows.
