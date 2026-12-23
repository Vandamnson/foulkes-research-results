# Internal review of the marked-part comparison

Research draft of 23 December 2026. This is a self-review. External mathematical review and formal verification are pending.

## Bounds and endpoints

1. The [necessity argument](Jets.md#1-the-comparison) assumes the source on the right is nonzero. If its largest allowed size $W+d$ is large enough but $W$ is too small, the left rectangle is empty for the statistic even at height $H+d$. Otherwise subtraction of the common rectangle leaves the unique smallest extra diagram on the right. At $r=1$ there are no additional selected sizes. At $k=1$ extra copies of size one do not change the count of distinct sizes.
2. In [Lemma 2](Jets.md#2-moving-a-gaussian-polynomial) the two endpoint shifts follow from an unshifted comparison and reversing both sides in the degree of the larger Gaussian. Unimodality of the larger Gaussian gives the intermediate shifts. This is a statement about individual coefficients. No unimodality of a difference is used.
3. In [the largest-part calculation](Jets.md#3-splitting-at-the-largest-part) each distinct size below the largest is marked at most once. Extra copies can occur in the remainder. A fixed marking has a unique remainder, including when the largest size is repeated. Counting exactly $H+j$ rows after restoring the $r$ removed parts gives the extra factor $x^{h+j}$. A fixed width uses one summand only.
4. With $h=0$ the recurrence calls $h=-1$ with $j\ge1$, so the first height remains nonnegative and the subtracted product vanishes. With $w=h$ only $e=1$ is needed at the initial step. At the two endpoints of $1\le e\le w-h+1$ the relative shift in (7) is the full area difference or zero.
5. In [the reversed formula](Jets.md#4-pairing-after-reversal) the maximum degree of the first sum is $M$, and that of the second product including its shift is $M-jg$. The proof reverses in degree $M$ even when the leading terms cancel. For $\ell>h$ there is no negative summand. For $\ell\le h$ the difference of the two areas is $(w-h)(j+\ell)$, which includes the factor $j$ even when $\ell=0$.

## Checks and scope

* The [adjacent calculation](threshold.txt) locates 12,650 failures out of 42,550 unrestricted comparisons. Every failure and every success agrees with the sharp criterion, including the empty cases.
* The [layer calculation](layers.txt) checks 70,785 whole comparisons with $0\le H,W\le10$, $1\le k\le13$, $1\le d\le5$ and $1\le r\le H+d+1$. It compares 15,275 pairs of layers with direct enumeration. The enumeration recursively adds actual rows and detects a new allowed size when the new row is shorter than the preceding one or is the first row.
* The [pairing calculation](pairing.txt) checks 4,950 reversals and 19,800 recurrences. It uses $0\le h\le w\le8$, $0\le R\le4$, $1\le j\le6$, every allowed $e$, and $1\le t\le4$ for the recurrence.
* At $k=1$ the previously proved whole-rectangle comparison remains the same. The higher thresholds concern other weighted counts. The [ordinary comparison](Jets.md#5-the-alternating-sums-in-the-ordinary-comparison) in this note is a comparison of candidate correction terms only. The differential and the top cohomology of the free divisor roots are outstanding issues. No extension of the known range for ordinary multiplicities is claimed here.
