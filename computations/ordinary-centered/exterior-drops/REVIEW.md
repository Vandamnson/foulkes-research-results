# Internal review

The results in the [draft](Proof.md) await independent mathematical review. The checks are exact arithmetic. There is no proof assistant verification.

## The implication for ordinary multiplicities

At even reference width $r$, the number of missing rows of the input is $m=a-L$. In the binary comparison $u=a-n$ varies with $L\le n\le a$. The truncation in the [mixed argument](../common-roots/Mixed.md#2-reduction-to-a-bound-for-the-resolution) is $c=a-ru-E$. Thus $n-u-1-c=(r-2)u+E-1\ge0$ when $u\ge1$, including $r=2$. The target can have additional occupied sites. Independence of the lifted terms suffices for the lower bound on its multiplicities.

The two uses of the last form in the [binary argument](../common-roots/Odd.md#1-the-last-two-factors) are different. At index one we use the splitting on a projective line and have to allow an arbitrary further tensor multiplier. Hence the scalar test in [layers.py](layers.py) also checks that weight two can absorb the scalar deficit. At higher indices we use the highest product and test all possible losses in the lower summands. At $i=u$ the argument relies only on the character of that last multiplication.

There is a genuine gap between this test and a necessary condition for (2). At adjacency and large $h$ the single layer $i=1$ can lose a scalar when the string highest weight equals $h(h-1)-2$. For $i>1$ only $i=u-1$ with $u$ even is left by the argument in that range. Finite cases appear in [the check](layers.txt). Failure of a sufficient test here is no counterexample to ordinary Foulkes.

## Sign calculations

The [coefficient proof](Coefficients.md) uses $N=2h$, even, so each exterior power has even degree. The input list for the finite recurrence has odd length and only one middle coefficient. The preceding list is centered after a shift of $h-j$. The recurrence checks the total dimension of every Gaussian. A [different calculation](audit.py) forms the shifted product directly and agrees at 1,198,642 coefficients for 415 pairs. It also verifies all 26 signed numerator groupings at $h=201$, 727,922 coefficients at larger indices than the finite range, and 5,425 string products.

In the small-index proof the initial reciprocal coefficients vanish at negative arguments. In the strip tests the contributions of terms beyond the current strip are bounded using prefix maxima, including the possibility of nonmonotone reciprocal coefficients. All unbounded residue tests have a fixed set of active terms. At the initial edge of the large-index proof the only possible new loss in the induction from $j-1$ to $j$ is at $j+1$.

The analytic step has an exponent list of length $m=j+1$. Its prefix has length $m-1$ and there is one other denominator, $h=N/2$. The normalized scale test accounts for that denominator explicitly. For the integral beyond $u=1$ at large tilt a single prefix needs the sharper one-prefix mean bound. The finite product in this calculation carries one fixed-point scale, which is taken into account before taking its square root. The larger two-prefix mean estimate would not give the needed upper bound with the same integration grid.

The proof uses the linked estimates and module constructions. Reproduction here runs the additional checks only.
