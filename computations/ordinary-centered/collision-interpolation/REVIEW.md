# Internal mathematical review

This is a self-review of the proposed argument. Independent mathematical review and formal verification are pending.

## Collision spaces

* The upper estimate uses the map out of the shear invariants. Interpolation at generic distinct inputs suffices for injectivity. No extension from prescribed data on the collision loci is assumed.
* The bound at a partition with smallest part $m$ vanishes if $R<0$ since $P_m=mR-(m-1)p$. This handles partitions without singletons. The column count condition is $k-2\ge\ell(\nu)$ for nonempty tails.
* At $n=1,2$ a nonempty tail is impossible. The empty tail has the single row in the term of length one. Removing it leaves the contribution at $B\ge2$. The counts in Section 5 remove the same row before comparing dimensions.

## Character calculation

* The top argument $c+1-k$ can be negative. The negative-top convention is essential at $k>c+1$. In the other direction, if $R<c+1-2k$, truncation at $j=R$ can lose the top cohomology contribution. These cases are checked separately.
* In the recursive proof the degree of a numerator for $h>c+1$ is bounded by the new twist. After shifting by $h$ this is at most $R+c+2-h\le R$. The coefficient identity may extend beyond the support of the recursion, and its negative-top continuation is not used outside that support.
* In the dimension calculation the transpose of the tail is used on the two transverse letters. In (14), the top two rows may each leave at most two boxes in the skew factor. The four cross factors remove all degree variation in those rows. After removing the single row, every possible loss has positive dimension at $x=y=1$, so equality of dimensions certifies the upper spaces separately. This step cannot detect a missing transverse type after specialization to two letters if the original tail has width larger than two.

## Ordinary comparison

* For the family in Theorem 3 the two contributing lengths are $a-1$ and $a$. At $a$ both orientations give the same character even for gaps greater than two. The factor at length $a-1$ is $[m]$. Removing it in the character order is unsafe, as the recorded example at $a=5,b=6$ shows.
* In (18) the two middle bundle terms cancel as Euler characters. The twist $1-m$ has zero Euler character at $m=2$. In (19) one must multiply by $[2b-m]$ before claiming positivity of the middle term when $d$ is odd.
* The support argument checks overlaps of step-two intervals, including the lost central string when $d=1$. In the residue class $m\equiv1\bmod4$ the highest vector of weight six in $G(4,3)$ supplies the missing residue. The low cases $m=2,d=1,2$ use the third summand of (19).
* The all-degree equality computes the individual multiplicities in a wider class than the sign theorem. It does not compare arbitrary fixed lengths or provide a map on the original symmetric powers.
