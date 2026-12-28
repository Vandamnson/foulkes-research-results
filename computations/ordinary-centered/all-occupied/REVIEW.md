# Internal review

The [proof](Proof.md) awaits independent mathematical review.

## Counting the contributions

The relation uses the positive part at the last twist even when $K<0$. The alternating sequence below it starts positive, and the zero twist cancels. At each common index the top twist can be used only alongside the pair beginning at $\rho-1$. Both methods using it require that index. This prevents using the same contribution twice. The positive term at $i=h$ is outside the pair at every step. At the single remaining twist one uses the exterior factor $[M]$.

The [supplementary comparison](verify.py) starts with the products indexed by $(h,i)$ and removes them as they are used. The sum agrees with the signed expression from the two original orientations on the [example set](verify.txt).

## Bounds and parities

The smallest possible first Gaussian index before either of the two steps is at least eleven. The lower total parameter in the shift theorem can be one less than $S+P$. The case $P=5$ only uses the large bracket argument, which does not need shifts of the polynomial with second index four.

The factor $C=[2]/2$ changes parity at a cost of at most one in the largest bracket length. Both reductions account for that change before comparing the intervals of lengths. The parameter program checks the parities and all bounds at every accepted choice. In Section 6 the two consecutive lengths $P,P+1$ can be interchanged so that one has the parity of $N+1$.

## Matching at fixed parameters

The last matching test allows radii above the shift bound. One first subtracts full irreducible strings above that radius. The test on all smaller weights ensures the remainder has nonnegative coefficients. This condition persists with increasing radius. A separate argument handles the shifts arising from the assigned weights, including the contribution at zero. The finite products omitted by this test use the original three terms, including the top term only with its actual positive coefficient.

## Scope

The occupied inequalities hold term by term in the site count. Corollary 2 additionally needs one of the tests for (3), except where the comparison is automatic. No sign claim is made here for arbitrary corrections or for a canonical map.
