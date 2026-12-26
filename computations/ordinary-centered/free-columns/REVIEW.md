# Internal review of the overlap criterion

Self-review of [the main proof](Proof.md) and [the partial removal calculation](Partial.md). The conclusions depend on the earlier projection theorems identified there. Independent review and formal verification are pending.

## 1. Which comparison is obtained

The map starts at the square with $b$ sites, even though the ordinary source has $b-1$. The overlap bound is used twice. It gives equality of the source, the square, and the space on the remaining sites, and it excludes a free excess column of degree $b$ in the kernel. The first use requires $m+o<2(k+1)$, with equality allowed at $2k+1$. The intersection estimate holds before cancellations of the relation factor by containment of both copies of the linear-site label.

Restriction through the quotient is well defined and adjoint to constant-site multiplication on harmonic representatives. This gives surjectivity before the dimension argument. In (5) of the main proof only the excess variables at the chosen sites are set to zero. Balance removes their positive variables from the input, while the multiplying polynomial still has all the free first-row factors. Substitution on the fiber commutes with isotypic projection even at this special matrix.

## 2. Recovering powers and their coefficients

Each extra letter occurs once in the test, supplying the $A$ entry in its own determinant. The remaining first two row degrees are $k,k-\delta$. In particular the odd degree in the binary product theorem is controlled by the penultimate row, independently of the parity of the original width. The extra odd term cannot be dropped by dimension counting. The repeated-derivative identity, independence from all derivatives of the product, and strict inequality $h_j<N$ together eliminate it.

The decomposition first takes place on the differential tensor. Reconstruction commutes with the column group, since polarization, alternation and multiplication are natural maps. The factorial pairing verifies that the composite on the irreducible highest space is a nonzero scalar. This makes the individual reconstructions intrinsic even before proving regularity. No independence of all possible expressions (10) is assumed.

For polynomial extension the codimension $d(N-1+d-p)$ counts the increase of dimension of the $Z$ fiber over a rank drop. Extending the coefficients on this deleted incidence variety precedes the use of Pieri on the free column. For partial removal, independent powers of degrees $k,k-1$ need three-column independence because the list has length $K>k$. Deleting three columns costs codimension $L-2$ on the bundle. The exponent recovered at the end is $b$ in both proofs.

## 3. Checks and examples

The [ordinary calculation](ordinary.txt) uses a logarithmic derivative for the symmetric algebra on degrees at least two, and the finite mixed formula at each site count. These share power-sum transitions. Four of the six examples have zero slack. At $b=16$, $k=13$, $\delta=0$, $\alpha=(5,5,5,4)$ and $\gamma=(3)$ the source, square and all intermediate counts equal $680$ and the target is $1645148$.

The [boundary calculation](transition.txt) checks 534 ordered label pairs of weight through ten with at most four parts each, integral $q=(m+o)/2$ and room for both site counts. There are 368 positive changes. The six larger examples give positive changes of one or two. The family in the partial removal argument has change one by the all-even label on the excess side. Direct quadratic computations check $s=5,7,9$ in that family.

The [minor check](minors.txt) takes products of initial minors with a singleton power. It applies all differential minors of the specified heights, tests the alternating extra derivative and reconstructs the input. Terms in the alternating sums vanish individually for the maximal-weight examples. The other examples include cancellations, with 1,032 nonzero terms at heights $(3,3,2)$. The [independence check](separation.txt) evaluates the $k$ powers of degree $k-1$ and $N$ derivatives on integer points modulo a prime. Full ranks thus witness nonzero integer minors for these examples.

In the growing family the $t$ selected twos must be grouped with the initial $r$ twos. Treating the two groups as independent symmetric algebras would give an unjustified multiplication step. After grouping, the remaining degrees are at least three and supply one-row factors on both sides. The [family checks](family.txt) test the interlacing of the resulting labels for 62,498 admissible choices of $(s,t)$ through $s=500$. These are lower bounds from distinct generator profiles. The computation does not evaluate the full plethysms at these large widths.

No part of this argument treats all possible overlaps. Losing dimension on restriction beyond the stated numerical range need not cause a failure of the ordinary inequality.
