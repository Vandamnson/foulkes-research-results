# Internal review

Separate internal readings checked the two-label estimate and its use in the adjacent argument. The checks below complement the proofs. This draft has not been independently refereed or formally verified.

## Marked coefficients

In [the decomposition](Cap.md) the average is taken on the coefficient expressions including their marks. This is why the exchanges can be used on each summand before summing. In [the last power](Two.md) the space of families is enlarged when subtracting odd-degree ambiguities. Summation of the enlarged space covers the actual defect. Its kernel contains all the stated ambiguities, with independent leading terms at the indicated filtered level. In particular the argument does not need a chosen linear splitting to contain the ambiguous families.

The leading component of positive degree $r$ in the second label is tested after restricting the outside arguments to the sum-zero space. The lift from outside support at most $M-1$ uses at most $M$ labels after the copies of the second label are restored. Terms of higher degree in the second label do not alter the test on this associated quotient. In formula (4) of the last power, taking a boundary in an unmarked slot kills the unknown next coefficient by the square-zero contraction.

Column changes preserve full support because they commute with scaling each outside label. This is needed to apply Pieri to the entire generated submodule. In Section 5 the part with the most new singleton labels is injective on the generators with fixed positive distinguished degree, and its number of labels of degree at least two is strictly less than $M$. This proves disjointness even if terms of smaller singleton count would overlap.

## Endpoints and exponents

In [the adjacent calculation](Combined.md) the two largest exponents occur only for $t=K$. For $K=3$ the penultimate exponent is two. Its residual degree one is taken on the $N$ outside labels and is fixed by the swap of the two distinguished labels. For $K=4$ the comparison uses the sum of the two small-support contributions. The individual standard and two-box tails can have negative surplus. For $K=2$ there is no lower-support budget. The odd supports are separated from the degree-zero contribution, which only needs a single even-support component when it is nonzero.

The adjacent endpoint $K=1$ is included in the earlier second-width theorem, which permits third part equal to $a$. For further gaps only the earlier first-difference range $B-i+q\le a$ is used.

## Checks

* [Endpoints](endpoints.txt) verifies 210 labels and gives a minimizing partition at each parameter pair. The two zero minima occur for $\nu=(5^5)$ and $\nu=(3^4)$.
* [Numerical inequalities](combined.txt) checks 1,083 parameter pairs, 372,978 extractions, 6,438 scalar comparisons and 22,701 grouped inequalities. It enumerates 324,632 incidence multisets at $K=2,q=5$. The ten survivors of the degree-zero restrictions have the required doubled star form.
* [Pair ranks](pairs.txt) uses $\nu=(q)$ at eight parameter pairs. In this case the pair tensor is a degree-$q$ polynomial. A basis uses the second coordinate and products of power sums of degrees two through $N$ on the centered outside space. The script polarizes on contractions of actual two-columns and adds the swapped expression. It enumerates unordered edge multisets covering all the labels, identifying rows by outside relabeling. After subtracting the one-dimensional ambiguity for odd $q$, each nullity is at most the bound obtained before the final scalar comparison. At $K=2,q=5,6$ both corrected nullities are one.
