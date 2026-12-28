# Internal review

The statements have been checked against the following possible failures. This is an internal mathematical and computational review. There has been no independent review or formal verification.

## Scope

The ordinary result requires both the two-column tail and the area bound. The occupied assertion without that bound in Section 6 only treats the double sum for the stated gaps. An argument for the remaining hook would be necessary to deduce all ordinary multiplicities from that assertion. No claim is made about rank of the canonical map.

## Algebraic checks

- In (5) the upper weight is removed for $B_j$ and the lower weight for $B_{j-1}$. Removing the same end in both terms changes the signs and the lengths needed for the inclusion of intervals.
- The long-string test uses both input and output lengths at least $h$. The exchange in (2) permits $u\ge0$. The reduction modulo $h$ in the diagonal argument uses the weight inequality in the correct direction, with the new smaller endpoint at most $u+2h-2$. The short output estimate is applied to the entire original product.
- Each grouped string in Section 2 is an interval of highest weights of step two. Subtraction stops at $h-2$. The largest index used in the comparison across the center of these intervals is $2h-2=L-1$.
- In (15) the inequality $K\le n-2$ depends on the area hypothesis. The $K=2,J=4$ case needs the extra factors in the earlier odd-gap argument. When $J\ge5$ and $L\ge259$ neither the exceptional list in Pak and Panova nor the missing weight two steps below the top intervenes.

## Analytic checks

- The cycle bound for $f\ge3$ uses complete periods after reflection. In the exceptional cycle type $(3,2)$ the sine inequality gives an extra inverse factor of $N$. The rational checks include $n=5$ and the change to the two large-index estimates at 96.
- The widths $W$ and $L$ differ by one. The bound for $Q_j$ includes the interval between $\pi/W$ and $\pi/L$. Its prefactors use the actual difference of dimensions. The integral at a single index uses $r=n$ or $r=j$, while the product uses the effective scale $n+j(W/N)^2$.
- The extension of the second difference bound allows some negative coefficient indices in the short-width formula. The partial fraction continuation at infinity justifies the zeros. The absolute error polynomial is evaluated at the larger nonnegative argument.
- Both polynomial checks have specified degrees before any finite difference tests. For the diagonal check all changes of sign of the coefficient indices have already occurred by the first allowed value of $h$.

## Rechecks and dependencies

The [test log](checks.txt) includes all long-string lower endpoints at $L=259,261,319$ by suffix maxima, 90 full Gaussian products, 208 ordinary comparisons and 108 comparisons of both sides with transverse extraction. The test products use integer packing and direct weight subtraction. The output of the rational checks is recorded separately in [tails.txt](tails.txt), [arcs.txt](arcs.txt) and [short.txt](short.txt).

The reduction to ordinary multiplicities uses the [two-column splitting](../two-column-splitting/Proof.md), including its finite cases, as well as the [odd contractions](../odd-contractions/Proof.md), [even gaps](../even-gap-transfer/Proof.md), [adjacent comparison](../super-characters/Adjacent.md) and [one-two hook](../hook-recurrence/Proof.md). Their independent review status carries over.
