# Internal review of the even-tail calculation

28 December 2026. This review records checks within the investigation. Independent mathematical review and formal verification are pending.

## Ordinary comparison

* At twist two the shorter kernel initially starts at $M-1$. Its scalar at that number of sites belongs to the rectangle pair. Removing it leaves a shifted ideal in positive degrees. At exterior index two the last surviving scalar from this ideal has total degree $-1$, and its only possible differential lands on the other scalar at $M+2$.
* The positive full row at twist two has higher binary constituents for larger site counts. The inner calculation at $M$ uses only the initial $U_2$ and the nonzero multiplication into twist three. For $M+1$ the generation argument uses the quotient module truncated at three. It needs no identification of the degree-two quotient with a tensor product.
* For (8) the two marked slots are distinct. All contraction terms in the rational Pieri product have fewer than two slots available, and the two-slot residual representation is the square of the determinant. This gives one invariant even at $w=1$.
* The condition $2s>p$ kills twist zero and removes the possible generator at $s+1$. At the penultimate shift the empty singleton coefficient contributes one. The boundary at $w=1$ lacks enough remaining degree for the extra moving-pole contribution.
* The comparison at $a=L$ uses only pure products. At $a=M$ the exceptional pair $(6,7)$ with $w=2$ is included in the [direct cycle calculation](cycles.txt), as are the two tails at $(6,9)$. For $a\ge M+1$ the two full degree-one terms in (1) have the same order. Retain both low shifts at $M$ and the degree-two shift at $M+1$ before comparing. The consecutive twist-one compensation uses separate coefficients.

## Binary comparison

* Equation (3) in [the binary argument](Neighbor.md) was checked by ordinary Gaussian multiplication for 405 choices. The $W_i$ terms sum to zero by the two added endpoint weights. The cost of a shift is $[D]$, and the coefficient subtracted at the current index is $[D+2]$. Interchanging these would change the expression.
* In Lemma 1 the top two remaining exterior steps give (4), including $J=2$ with negative subscript interpreted as zero. Cancelling the denominator of length $J$ in its first term bounds the polynomial degree by $J-1$. The two fixed endpoints in the progressions are covered before the free residues are taken.
* For the two larger-index subtractions in Lemma 3 the intervals of deficits are consecutive. Their last index is at most $2N-3$. The two corrections at deficits one and three are supplied respectively by the first and second symmetric multiplication kernels. The final product at $k=1$ uses the additional orders from the classification at a loss at two, since a bound by the two immediate neighbors alone can fail.
* The section estimate for $S_i(n-2)$ uses the first syzygy directly. The gap-one scalar tests at $i=1$ use the line splitting to restrict the relevant orders. For $m\le43$ the support test leaves ten direct products, all genuine in [the sign calculation](signs.txt).
* In the cone calculation each change of polynomial is recorded before forming the differences, including the extra shift by one for the growth test. The sector subdivision covers shared boundaries, and the heights differ in unit steps, giving determinant of absolute value one. Arithmetic uses signed 128-bit intermediates with an explicit storage check. The two compiled certificates also passed a local run with undefined-behavior checks enabled. The table evaluator in the four fixed indices agreed with separate binary products on 192 sample rows.

## Scope

The [original plethysm tests](ordinary.txt) recover the occupied numerator before applying signs. There are 120 comparisons at gaps one through four. The [cycle calculation](cycles.py) verifies the small ordinary exceptions by a second extraction and checks degree three for up to four twos. These finite samples complement the unbounded proofs. No assertion of a resolution of the unrestricted conjecture is made.
