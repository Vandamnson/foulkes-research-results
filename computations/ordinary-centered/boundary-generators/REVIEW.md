# Internal review

The [draft](Proof.md) awaits independent mathematical review.

## The cutoff

At negative $K$ the last bracket in the alternating sum is zero. Its missing first cohomology contribution appears in the Euler calculation at $s-1$ only when $\rho=1$. We retained both signs separately before applying (9). With one trailing one the combined coefficient at this first site count is zero, in agreement with the [ordinary reconstruction](comparison.txt).

The proof at $f=1$ needs the original character calculation in positive degree starting at two. For this tail the [cohomology calculation](../shared-row/Proof.md#21-the-two-cohomology-degrees) already treats every $f\ge1$. The even-gap transfer uses generation in degrees at most $s$ from its Tor statement. No incidence bound on $3+v$ is required.

## The coefficient at infinity

The polynomial term is taken in the second variable after fixing transverse degree $v$ in the third. Its top exponent is attained only by taking the leading factor from the last Vandermonde and only interactions using both remaining variables. For moving poles the top exterior powers have degree two and three. At $v=2$ the latter cannot occur. The [symbolic check](coefficients.py) clears all three Gaussian denominators and treats the powers of $z$, $z^v$ and $z^f$ independently.

## Positivity

In the third site calculation the lowest subtracted weight is strictly above two. This protects the needed difference between the multiplicities at two and zero. For the other sites the [extra finite check](exceptions.txt) uses $n\ge v+2$ in place of the older condition $n\ge3v$. The endpoint of the adjacent estimate is still covered by $0<v<nP$.

For the correction both orientations of (13) were checked using reflection. Taking the smaller of the two largest downward shifts is legitimate because the same sign is used throughout a chosen expansion. The adjacent formula uses $H=a-v$ and $W=a+1$. Both an occupied test and a correction test are required. Neither piece alone supplies (1).
