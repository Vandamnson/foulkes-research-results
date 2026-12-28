# Internal review

## Scope

This is an internal review of a proposed proof. The comparison of the kernel concerns every $t\ge4$ and $s\ge t+3$. In the ordinary application the extra term of the [splitting](../four-splitting/Proof.md) has $t=s-3$. The hypothesis there that the tail begins with two fours is retained. The result leaves the adjacent scalar range specified in [Theorem 2](Proof.md#1-two-results).

## Points checked

* At the last index the coefficient in (4) is negative. The proof treats both sides of $d=2t$, with $B_{-1}=0$ for $x=t$. The equality $d=2t$ belongs to the even-gap argument.
* The second exterior inequality requires an index at least eight. It enters only for $J=x+t$ with $x\ge t\ge4$. The high-output argument uses a character multiplied by $z^a+z^{-a}$ only at outputs at least $a$. The short-output proof uses the normalized integral with dimension restored in the final comparison.
* For the integral involving $B_{j+1}$ the Gaussian index is the smaller of $j+1$ and $L-j-1$. At $j=h-1$ this is $j$. The scale in the upper bound is changed from $L$ to $L+1$. Both adjustments are included in the constants.
* In the adjacent calculation the factor $G(i,k)$ cannot simply be replaced by $G(i+1,k)$. The proof treats the earlier terms with their actual factors and checks the small products needing them. The extra central index six in the finite check includes the support of the exceptional four-term block.
* The five-site sign at gap three fails on one scalar. The direct ordinary checks at $(6,9)$ include every tail in the all-even application that can use five sites. At four sites the smaller positive twists are absent by size.

The [reproduction instructions](README.md#reproduction) distinguish finite proof steps from identity tests. The argument uses earlier drafts, including their analytic bounds and finite checks. Independent review and formal verification are pending.
