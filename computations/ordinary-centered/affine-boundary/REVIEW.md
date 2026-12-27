# Internal review

This is a self-check of the [draft](Proof.md). Independent review and formal verification remain pending.

## Dependence on the degree assumptions

1. The uniqueness of the individual inverse uses $c>n-1$. For $c>n$ solvability is a hypothesis in (1). In the adjacent case $c=n$ equal dimensions supply it.
2. The inference from the gradient at $s=0$ uses only the transverse derivatives. It gives $A_{[n]}R=0$ exactly, since the derivative of $A_i$ contributes the negative identity. Vanishing of $R$ suffices for a global lift by translation and homogeneity.
3. A possible cancellation in the exterior derivative between different full sites requires two degrees $c-1$ after differentiating. Their other sites are still alternating in the alternating problem. This gives the strict cutoff $2c+n-3$ for $U$. Under $n\ge 2p+4$ the stated range is below this cutoff.
4. The terms indexed by $i,h$ in (11) need only alternate outside those two sites. The stronger count using all but one site applies to (12). To pass to (16) restrict to maximal support of the latter collection. Every operator between these collections decreases low degrees and keeps site $i$ positive. This is why support cannot enter from a smaller set. Formula (11) is used for the second line only at $u<n-1$.

## Checks on the estimates

The $s$ letters already present in $P_u$ must be distinguished from the $u$ derivatives in the low sites until polarization. Counting bracket positions yields the squared singular value in (17). On adding $r$ more directions, multiplication can change the second row by any integer from zero to $r$. The factor $r+1$ in (18) allows for all of them. Bounding the inverse of $P_v$ alone would lose the cancellation against $P_{v+r}$.

For positive series degree $r$, the second coefficient in (13) can have absolute value one when all derivatives are at the omitted site. This can happen in only one off-diagonal equation and it retains the factor $1/(n-1)$. The other terms have the additional binomial denominators in (14) and (15). The sum in (20) allows all redistributions preserving the support. The loss of seven comes from a common mean that the constant coefficient system alone cannot see. Alternation rules it out quantitatively by exchanges with two degree-one sites. When $p=0$ there is an empty site, which determines the mean without that estimate.

[Coefficient checks](series.txt) compare the two expressions before any norm bound. The [chart ranks](chart.txt) are computed over the rationals, with every pivot reduced by an integer common divisor. At $n=c=5$ and transverse weight $(4,3,3)$ the 421 alternating columns give rank 330 for the interior equation and rank 346 after adding the receiver equations, agreeing with the full translation rank. This particular finite check goes beyond the numerical threshold at $p=1$.

## Ordinary comparison

At a collision the donor fixed to the receiver contributes the Euler factor $n$. The other factors act diagonally on the affine chart, killing a monomial exactly when a remaining site reaches $n$. A term with another site of degree $n-1$ requires distinct nonconstant monomials in the remaining $n-3$ positions. Excluding that term allows comparison of the first Taylor coefficients in the change of origin. This part only uses the degree gap and alternation.

The [collision checks](collision.txt) also include a loss of dimension two at $n=4$ in four letters and a loss of dimension one at $n=3$ in three letters. These tests lie outside the proved range and in larger dimension than the relation problem at that $n$. They do not contradict the result.

At $n\ge6$ the earlier sufficient area bound on $\lambda$ is $U+n-1<\lfloor n^2/4\rfloor+2n-2$. It follows from $U\le3n-5$ because $\lfloor n^2/4\rfloor>2n-4$ there. No increase of the asymptotic ordinary comparison region is inferred. The result concerns the specific tests on the determinant reduction and the single receiver.
