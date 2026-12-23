# Review of the consecutive-drop argument

Internal review of 23 December 2026. This draft and the earlier inputs still require independent review. No formal verification is claimed.

## Scope and dependencies

The [preceding comparison](../binary-drops/Drops.md#1-main-results) allowed $(1,1)$ and $(2,0,2)$ and excluded $(2,1)$ and $(2,2)$ in its conditions on the drops. The [new calculation](Ties.md#4-which-layers-can-communicate) allows weight equality and an excess of one on pages two and three, plus equality on page four. The conclusion uses the same numerical bound on the second row. Larger excesses such as the one allowed by $(3,2)$ with intact intervals remain unresolved by this proof.

The argument uses the [truncation and outer filtration](../binary-drops/Drops.md#2-taking-the-two-cohomologies-in-order), the [three-term calculation at a fixed shear degree](../binary-triples/Triples.md#5-the-second-differential), [incidence vanishing](../binary-incidence/Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility) and the [marked-part comparison](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison). The second differential in the three-term calculation is already included in the initial layers. The page number in (4) refers to the subsequent maps between shear degrees.

## Filtration audit

1. The first possible target site count is $m+l+r$. The source has $l+r-t$ free arguments there, even when it has already been restricted. Removing the triangular cost $P_{l+r}$ from the source cost gives exactly (15). The case with no free argument in the source additionally requires equality of the two offsets.
2. In the filtration within one $h$, the first $Z$ and last $Y$ are individual layers with multiplicity. This uses the ordering of the two direct sums at the low and high entries of the three-term argument. When two copies of $Y$ occur inside the same direct sum its refinement can put their sum at the end. No splitting of the extension between different offsets is used.
3. The maps of one page can be processed starting at the smallest source shear degree. An incoming image lies in the kernel already computed there. The outgoing changes in (13) leave both potential receiving layers unchanged, even at page two where $X,W$ each have one restricted argument but their shifts differ.
4. In (17) the map from $U$ to $V$ is zero by the individual weight tests and finite filtrations. Within $f$ the layers at the larger $h$ occur first. Once an order-$k$ restriction creates $Z^+$, the remaining layers of $U$ cannot hit it. Within $g$ the lower target $h$ is tested first. After a restriction the new $Y^+$ copies have order too high to hit $W$. Thus the residual direct sums follow by complements for the constant matrices. The snake map then has just one possible component by (10). Arbitrary ranks are allowed in that component.
5. A large order by itself does not ensure nonnegativity. In (20) the number $v+1-t$ must be nonnegative. This is why rows lying strictly below the page index are refined at $t=0$ only. When $E=1$, the largest new cokernel shift is $2l+3$ at $t=2$. The limiting cases of the bound $2\sigma\le4+tq$ give equality for $q=5$ on page two and $q=7$ on page three.
6. At the last drop of size one or two the lower offset has no incoming map within the row. Its $t=0$ contribution cannot be lost by an outgoing map. For the second family the rectangle on the source side is nonempty. In (21) the summand $\ell=h+1$ of the reversed Gaussian identity has no subtraction. Reversing this term and restoring the shift gives the claimed lower bound. The example with $a=2^N$ compares specific hypotheses of other drafts and makes no general priority claim.

## Calculations

* [Label tests](layers.txt) check 24,196 combinations of layer pairs and effective excesses. They permit extra labels when a multiplicity might vanish. The shape calculation enumerates 87,380 drop patterns of lengths one through eight.
* [Map tests](arrows.txt) check 21,870 restriction character identities, 486 nonzero forbidden coefficients and 42,636 signed character identities allowing small ranks including the snake map. These are accuracy checks on the character formulas. They do not determine the ranks of the underlying differentials.
* [Ordinary comparisons](ordinary.txt) use [degree-cap extraction](../binary-incidence/Counting.md) on 15 partitions. The protected contribution is positive in eight. For $(a,b)=(22,23)$, $\nu=(8,6,4,2^{14})$ and $B=23$ it is six. The actual ordinary difference is $26\,009\,652\,467$.
* The [first family](strict.txt) is checked through $N=128$. The [second calculation](width.txt) tests 9,180 Gaussian lower bounds and 723 parameter choices. The large cases check the inequalities of the construction and do not compute the full plethysms.
