# Internal review of the mixed increments

Reviewed 1 January 2027. This is an internal mathematical and computational check. Independent review is pending.

## Scope and references

* The [single-two comparison](../hook-recurrence/Proof.md) is used for the ordinary sign at legal labels in its specified range. At $k=a-1$ the binary character itself is a product of unimodal factors. The earlier formulas in [One-two](../super-characters/One-two.md) were stated for $k\le a-2$. Section 2 therefore treats the missing endpoints explicitly.
* [Liu, §4.1, (4.1)–(4.3)](https://hexagonmath.org/pdf/2612.06971v1#page=7) describes the first difference as a comparison of two increments. Its formulas use dominant padded labels. We use the actual multiplicities with zero assigned to illegal labels and check that boundary separately.
* The theorem concerns a fixed family of tails, even where it proves a stronger sign than ordinary positivity. It gives no claim about the rank of the canonical map.

## Points checked

1. In the two-letter exterior specialization the pure $x$ coefficient cancels before division. This eliminates both the $y$ term of the inverse Weyl factor and the unwanted monomial in the two-variable Schur extraction. In ordinary weights the recurrence multiplier is $(1+x)(1+x/q)$. The last numerator coefficient thus equals $q^{-1}$ times the last quotient coefficient, matching the direct check. In centered binary weights this same recurrence ends with multiplier one.
2. The centered factorial identity has no negative factorial at $k=a$ after the denominators of the two raw terms are cleared. There the factor $\langle a-k\rangle$ is zero. At $k=a+1$ the only term left is $\langle a-1\rangle C_a(b-1,a)$. This verifies the termination needed on passing to order $a-1$.
3. The exponent in the mixed product is $b-1+\binom{k}{2}+2L$. Its twice-center exceeds $ab-k-1$ by $2L+g-1\ge0$. In (5) the corresponding differences are $0$ and $L+g$. When $g=1$ the second summand is zero, and when $L=0$ Pascal's difference uses the zero convention.
4. The illegal smaller corner enters the mixed difference with a plus sign. Its virtual value is nonpositive by the reflection $B\mapsto ab-k-B$ with the area of that corner. When the predecessor $(a-1,b)$ is illegal, both terms from that smaller order are zero. This leaves only the first increment. The direct checks distinguish all four legality patterns.

## Evidence

The [recorded polynomial and Weyl tests](hook_mixed.txt) and the [direct slot calculation](exterior_check.txt) were reproduced. Of the 902 full Weyl differences, 193 have $k=a-1$ and 178 have $k=a$. Neither computation supplies the proof of the general identities.
