# Internal review

This is a self-review of the [draft](Proof.md). The proof and earlier project arguments it uses still need independent mathematical review and formal verification.

## 1. Two images and their domains

The chosen width is $a$, so the source and target have the same odd permutation twist. The respective numbers of core rows are one and two. The sign of the site difference is important. Every source site has one more row variable than core variable. Consequently the alternating sum on the larger set of sites drops to one summand at a zero column. One cannot assume the omitted-column operation itself passes to the quotient. The proof uses a row-equivariant section before alternating, then a restriction which is independent of the section.

For last row zero the loss calculated is the kernel of the **restricted** map $R A$. The proof takes $A$ on a complement to that kernel only. A second row module of the kernel's character comes from $B$ and has zero restriction by positive degree in every column. Thus no assumption on $A$ on the omitted kernel is needed. This is a comparison of ordinary multiplicities, with no conclusion about the canonical Foulkes–Howe map.

## 2. The projection and first variation

At odd degree the product itself is always in the kernel. Treating only powers of individual factors as the kernel would miss an entire exterior power of quadratics. To identify the coefficients as polynomials, the proof uses independence on an open set with complement of codimension at least two, verified by deleting triples of columns.

For the [first variation](Projection.md#2-a-coefficient-at-distance-t-from-the-top) the outside exponent lists have sums $a-s$ and $s+t$, so the exponents on the distinguished variable are $s$ and $a-s-t$. In developing the check I initially put $a-t$ in the second list there. This would make the list too long when $s>0$ and gave a failed numerical ratio. The check now enforces equal lengths at every recursion. The calculation in the proof uses the total distinguished weight $a-t$ throughout, giving $t$ pairs avoiding that variable. The common normalization of the variation for each fixed $w$ is necessary also when $\sum b_v=0$.

The [permanent check](variation.txt) compares 15,915 instances of the coefficient ratio with a direct matching recursion. The separate rational rank checks have nullity one at every listed multiplicity and order. In the proof the upper bound follows instead by descending the exponent at a fixed outside index. Each chosen weight has at most $t+1$ positions in its outside increment, so the set $J$ is available.

In the [monomial proof](Monomials.md) the two sources of a zero invariant are excessive concentration and the equal exponent lists at odd degree. Section 3 accounts for a scalar output of order one separately. In Section 4 the upper estimate on the selected large degrees uses $W\le4a/3$, and $a/6\ge4M(4M+2)$ for $M\ge2$ under the stated assumptions. The argument with singles and doubles uses the [previous finite even calculation](../one-deficit/Comparison.md#4-coalescing-the-linear-forms). The new examples and contraction searches are consistency checks.

## 3. The second image

In the [splitting argument](Split.md) the two initial slots are linear in the site columns and alternating in their core letters. Reversal changes the determinant and the permutation sign equally. For the other positions all determinant factors are squared. After imposing the two zero-sum conditions, each admissible ordering therefore contributes with the same sign for fixed deletions. The small full sums test this sign, including the fixed sign $(-1)^k$ in the chosen group order.

The dependent-square argument only requires a subset of more factors than vector dimensions within each group. The two edge sets in the proof must be disjoint as sets of edges. Vertices can be shared. For strict length two the six-edge set requires $k\ge6$, guaranteed by the rank bound. The numerical checks evaluate one functional per displayed diagram on zero-sum inputs. The character argument supplies the general spanning assertion.

## 4. Scope

At $a=11$ and excess $(6,6,5,3,2)$ the two ordinary multiplicities are $60$ and $35914$. The direct and complementary calculations both use the [Newton recursion](../linear-output/REVIEW.md#3-ordinary-character-checks). The smaller comparisons also use the [mixed weight calculation](../cubic-projection/counts.py). Agreement between those checks does not establish a general inequality.

The comparison uses [disjoint transfer](../disjoint-transfer/Surplus.md) when $\lambda_a\ge3$. For the remaining last rows, the hypothesis on $N$ is a sufficient condition for the projection calculation. It leaves a range with few rows of length $a$ among the first $a-1$, as well as the shapes below the penultimate-row bound. The unrestricted conjecture remains open in this project.
