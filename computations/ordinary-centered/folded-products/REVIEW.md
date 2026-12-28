# Internal review

The [draft](Proof.md) awaits independent mathematical review. These are the points checked in preparing it.

## Shift criterion and arithmetic

The reflected index in (4) is $2H-2-k$, while the increment in (8) reflects at $2H-k$. The two constants differ because the increment is indexed by its upper endpoint. The independent calculation through total 28 uses the full coefficients of a product, with arbitrary-precision integers. The large sweep instead updates a reciprocal product one factor at a time. Its modulus exceeds twice the maximum absolute value of each tested signed multiplicity. Both halves of the multiplicity range are sign checked, including reflected indices.

## Unbounded ranges

In the principal integral the two factors of $\sin\theta$ leave one sinc in the denominator of the normalized kernel. The lower bound uses a single remaining sinc, bounded below by $99/100$. The upper estimate for a possible negative contribution uses the entire interval starting at $157/(100N)$. For the outer interval the estimate at the smallest total is used only where the cycle proof applies. The intermediate totals are checked separately by independent choices. The large-output argument uses the unshifted multiplicities and the short comparison at $u=0,h=2$ for the Gaussian alone.

In the narrow calculation the polynomial from the pole at one is evaluated even when the requested coefficient is zero by a negative index. The extra constant in the bound explicitly pays for this extension. Forward differences of the polynomial are taken on the full integer grid, with the resulting inequality applied only on the correct parity.

## Ordinary application

One Gaussian index drops in the last term of (9). Consequently the allowed shift there drops by one. Splitting the zero weight creates shifts of size $N$. They are paired with shifts of size $N-2$ before using the estimate at $N-1$. The two small assignments retain the outer factor $[n+1]$. When the shift theorem does not apply, the comparison is checked on the whole pair (11). Neither individual positivity of the negatively signed summand nor positivity of an arbitrary correction is assumed.
