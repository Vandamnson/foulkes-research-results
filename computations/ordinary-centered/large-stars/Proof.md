# Degrees of vertices lying on cycles

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. A bound counting all incident edges

Keep the [hypotheses of the cycle bound](../cycle-bound/Proof.md#1-statement). In particular $b=a+1$ and we consider any sequence of ordinary failures with $a\to\infty$ and $\lambda_{a-2}\to\infty$. At each index use a nonzero letter highest vector $F$ of type $\lambda$ in the kernel of the averaged one-letter transfer $M$. The last two degrees satisfy $\lambda_{a-1}+\lambda_a\le 19$ eventually by the [penultimate-row comparison](../singleton-zeros/Proof.md#1-the-comparison) and [last-row comparison](../four-slot-transfer/Four.md#1-statements). Also no one row length occurs with boundedly many exceptions along a subsequence by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement).

Use $[ij]$ for the signed determinant derivative on the first $a-2$ coordinates omitting slots $i,j$. A product is persistent if, after adding any fixed number of doubled edges on fresh mutually disjoint pairs, it is nonzero on $F$ infinitely often. The [common receiver argument](../common-receiver/Proof.md#6-a-residual-family-with-equal-pairings) gives a largest number $p\in\{0,1,2\}$ of factors
$$
    [ij][jk][ki]\quad\text{or}\quad [ij]^2[kl]^2-[ik]^2[jl]^2
$$
on mutually disjoint labels whose product is persistent. Call any such product of $p$ factors $P$. For $p=0$ use the empty product. Say a graph on other labels survives if it is persistent together with some such $P$. Thus we allow the union over all maximizing products. There are finitely many choices up to relabeling.

**Theorem 1.** Every vertex on any cycle of a surviving graph has degree at most **22 in the entire graph**, counting edges even to vertices outside the cycle. A doubled edge counts as a cycle.

The [preceding bound](../cycle-bound/Proof.md#1-statement) controlled the number of cycles at a vertex. It allowed trees of arbitrary size there. The present argument bounds all direct attachments. It still allows large degrees away from cycles and requires the stated disjoint products.

## 2. A block supplying a doubled edge

We use the [output rule](../common-receiver/Proof.md#2-the-output-rule-as-a-coefficient-calculation) on $MF=0$. A triple indicates omitted labels. A receiver deletes itself in a triple containing it, and every other triple chooses a label distinctly, leaving two labels as an old bracket. Each unchosen old label donates to the receiver. At a fixed receiver signs on the choosing triples give the ordinary ternary Laplace expansion.

Use [the five- and six-label blocks](../cycle-bound/Proof.md#2-small-coefficient-spaces). These are linear combinations of products of as many triples as labels, with every label of triple degree three. If the receiver is outside a block, all its labels must be chosen there. Take private blocks as follows.

1. Supply $P$, using one block for each factor with a further disjoint doubled edge. Each of these blocks contains only the labels of its factor and two further labels.
2. In a block $A$ of six labels produce three doubled edges, including $[cd]^2$ on two specified labels.
3. Supply sufficiently many further doubled pairs in groups of three, on labels used nowhere else.

All these sets are disjoint. Block labels will be denoted by $B$ collectively, and the number of block triples is $|B|$. The other triples all contain $c$. Normally their other two entries will be outside the blocks. One test in Section 5 uses a label of $P$ as well. We record exactly what the competing receivers can do.

* If the receiver is in $A$, the other five labels of its block have internal old degrees $3,3,2,2,2$. This follows by the three remaining choices within the block. Such products are excluded with $P$ by [the residual cubic calculation](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two). The same holds for a receiver in any six-label block of group 3. Outside a hit block all other blocks are fully consumed. In particular a possible extra use of a label of $P$ does not affect the calculation of its coefficient.
* If the receiver is in a block of group 1, the remaining internal degree list has two threes and otherwise twos, on four or five labels. Each resulting product, after adding a bounded number of available doubled pairs if needed, is a sum of multiples of a single triangle or pairing difference on those labels and the added pairs. This is precisely the algebraic calculation in [Section 7](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two) using the two relations there. One can also use the ranks for two and three quadratic labels in the earlier [residual check](../common-receiver/residual.py). The summands thus still have $p$ disjoint factors when combined with the untouched blocks of group 1. Drop the remaining multipliers, and any other edges using labels of the hit block, when testing survival. In particular any product on fresh labels left after these deletions must survive with **some** choice of $P$ to contribute. This explains the union in Section 1.
* At every receiver outside $A$, the label $c$ is chosen in $A$ and cannot be chosen elsewhere. Thus the other triples $[cij]$ behave as edges $ij$. Unless the receiver is an endpoint, one endpoint must be chosen and the other gives a bracket with $c$. With a receiver at one end the other end gives this bracket. In a product of these edges the old number of brackets to $c$ from a given nonreceiver equals its edge degree minus one if chosen, otherwise its full degree.

All exclusions here and below can be enforced simultaneously for fixed tests. If a fixed product is not persistent, it vanishes eventually after some fixed number of further disjoint doubled edges. Additional differential factors preserve vanishing. Up to relabeling there are only finitely many active choices, hit-block types and products to exclude, even as the number of group 3 blocks grows. Reserve enough unused blocks for all the exclusions. At most one block is hit, and the fixed number of auxiliary pairs used in the second item can also be reserved. We first fix this number of blocks and then let $a$ tend to infinity. Thus the argument allows transfers from old labels after the differential products have been tested. It never assumes that the input to $M$ can be replaced by an arbitrary derivative.

## 3. An elementary transfer consequence

Consider a derivative $g$ of total order $k$ constructed by these blocks and further edges. Put $D=b-k$. Let $I$ be a set of at least four singleton labels outside the blocks, of old degree $D+1$, and let $Z$ be all positions of old degree $D$. Suppose $|Z|=D-1+e$ with $e\ge 0$, and the number of positions outside $Z$ is fixed as $a$ grows. Write $T_J=\prod_{j\in J}E_{uj}$ for transfers into the new argument $u$. We will use
$$
 \begin{array}{ll}
 T_J T_U g=0 & (J\subseteq Z,\ |J|=D-1,\ U\subseteq I,\ |U|=3),\\
 T_J T_U g=0 & (J\subseteq Z,\ |J|=D,\ U\subseteq I,\ |U|=2)
                                               \quad\text{if }e\ge1 .
 \end{array}                                                             \tag{1}
$$
Here and below we use $I$ for the singletons of the active star, with no other occurrences in the old brackets. Permuting them therefore acts on $g$ by $\operatorname{sgn}^k$.

The [singleton transfer argument](../singleton-zeros/Proof.md#5-the-character-on-all-other-slots) gives
$$
 E_{ij}g=0\quad(i\ne j\text{ in }I),\qquad
 E_{iz}g=0\quad(i\in I,\ z\in Z)\quad\text{if }e\ge1 .                    \tag{2}
$$
Indeed fix $D-1$ zero donors followed by two singletons. These transfers are strict and injective by adjunction in the factorial metric. Slot $u$ now has degree $D+1$. The last singleton can be varied outside the first two, and both directions vanish by equality of degrees. At $e\ge1$ any remaining zero position can donate last with zero result by the second line. Commuting through $u$ and cancelling the strict steps gives (2).

On $I$ the vector transforms by $\det^{D+1}$. A nonzero result requires $k\equiv D+1\bmod 2$, so $b$ is odd. For $e\ge1$ the first part on $Z$ is at most $D+1$. In fact taking highest vectors on $Z$ in the subspace with the indicated character on $I$ and the second vanishing in (2) gives highest vectors on $I\cup Z$, in that order. Complement at width $D+1$ on $Z$. The weight is multilinear and the permutation character is $\operatorname{sgn}^{k+D+1}=1$. Hence the complement is one row. All but at most one part on $Z$ are $D+1$. All cofactors include $Z$, so interlacing gives boundedly many exceptions to $b+1$ on the original type. This is impossible. Thus (1) forces $g=0$ eventually for $e\ge1$.

## 4. An additional repeated neighbor

Start with $[cd]^2$ and add a star of $q\ge18$ edges $[ci]$, using labels $i$ outside $A$ and all other blocks. We claim that **no such product with a repeated additional neighbor survives**. This is a statement about each fixed $q$.

If possible choose, over all surviving patterns at this $q$, a maximum $h\ge1$ of repeated additional neighbors. No additional neighbor has degree above two, by the [cubic calculation](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two) for a tripled edge with spare doubled edges. The cycle bound gives $h\le5$. Denote the $h$ neighbors by $H$, and use $I$ for the other $\ell=q-2h$ singletons. Then $\ell\ge h+3$. Choose a maximizing $P$ for which this pattern survives and provide the blocks of Section 2. The extra pairs in these blocks are disjoint from the star. Let $g$ be the total derivative including these pairs. With $k=|B|+q$ we have $|Z|=D-1+h$.

Use the following graph of $q$ edges, each interpreted as a triple by adding $c$ as in Section 2. This is the [redirection construction](../singleton-zeros/Proof.md#4-redirecting-one-edge) on a smaller set of positions.

* For the first line of (1), give each $x\in H$ a distinct partner in $I\setminus U$ by a double edge. Give $x$ one further edge to a distinct label in $Z\setminus J$. Join $u$ once to each member of $U$.
* For the second line redirect one of the edges to $Z\setminus J$ to $u$ instead, using only $h-1$ distinct labels there. Join $u$ to the two members of $U$.
* In either construction pair the other singletons by double edges. If their number is odd, insert one of them in a path from $u$ to a member of $U$ before pairing the others.

For every receiver outside $A$ other than $u$, the label $u$ gives a repeated neighbor of $c$ because it has edge degree three. Every $x\in H$ does too, unless it is the receiver. In that case both occurrences at its partner are unchosen, so this partner replaces it. Thus there are more than $h$ repeated neighbors among $q$ extra edges at $c$, excluded also for receivers in blocks of group 1 by Section 2. The other block receivers are already excluded.

For receiver $u$ all doubled pairs consume both endpoints. Any subdivision vertex must be chosen to avoid increasing $h$. All remaining choices are forced. The parallel choices give equal signs and the old star and donors are exactly those in (1). This contradicts Section 3 with $e=h$ and proves the claim.

## 5. An edge to a label of the fixed product

Use $[cd]^2$, a star on $\ell\ge18$ distinct additional leaves $I$, and one more edge $[ct]$, where $t$ is a label occurring in $P$. We claim that this product with $P$ is not persistent. We need this version with an overlapping label for the last contraction.

Use the same blocks. Write $g$ for the full desired derivative. Here $k=|B|+\ell+1$, so $|Z|=D$. For the first line of (1), use the three edges from $u$ to $U$, the pairing and possible subdivision of Section 4, and one extra triple $[ctz]$ for the unique $z\in Z\setminus J$. For the second line use the two edges from $u$ to $U$ with the same pairing convention, and $[ctu]$.

At any receiver outside $A$ different from $u$, the $\ell$ ordinary edges of this construction yield $\ell$ brackets at $c$. In the first construction the degree of $u$ on these edges is three, so at least two of these brackets are $[cu]$. In the second it is two. If both occurrences remain there are already two such brackets. If one occurrence was chosen, $u$ cannot be chosen in $[ctu]$ and $c$ was consumed in $A$. The last triple therefore gives $[cu]$, including when $t$ is the receiver. In all cases we retain a repeated additional neighbor in a star of at least 18 edges outside the blocks. When a block of group 1 is hit, we retain $[cu]$ if needed, and can discard a bracket involving a label of the block. Thus Section 4 and the exclusions in Section 2 apply.

At receiver $u$ both $c,t$ are consumed in their respective blocks. The extra triple gives $[ct]$, consuming $z$ in the first test. The pairs and any subdivision are forced as before, since another repeated neighbor would contradict Section 4. This gives (1) with $e=1$, proving the claim.

## 6. Only singleton neighbors outside the block

Now take $[cd]^2$ and $\ell\ge21$ additional edges from $c$ to distinct leaves $I$. Suppose this graph survives with $P$. Take the same blocks and let $g$ be the full derivative. With $k=|B|+\ell$ we have $|Z|=D-1$. Use just the three arms from $u$ to $U$, any subdivision and the double pairs on the remaining leaves. Section 4 again excludes any receiver other than $u$ outside $A$. It also excludes any unwanted choice at a subdivision. We get the first line of (1) with $e=0$, so $g$ transforms by $\det^{D+1}$ on $I$.

The next step uses that the derivatives are unprojected. On a leaf $i$ apply the cofactor relation
$$
                    \sum_j \partial_{(z_j)_v}[cj]=0
                  \qquad(1\le v\le a-2)
$$
with all factors except $[ci]$ in place. The possibilities for $j$ other than $i$ and the zero labels are as follows.

* A second leaf is excluded by Section 4, and $j=c$ gives zero. Slot $d$ gives a tripled edge. Any other endpoint of one of the additional doubled pairs gives two doubled edges joined by $[cj]$. That subproduct has degrees $3,3,2,2$, so is excluded by the residual cubic calculation. Reserve enough other pairs to cover the possible loss of one of the extra pairs.
* Labels in the actual factors of $P$ are excluded by Section 5, since at least 18 ordinary leaves remain.

In these uses of earlier exclusions the number of doubled pairs in $g$ may be made sufficiently large in advance. There are finitely many patterns up to renaming even for the move to an added pair. Multiplying by $(z_i)_v$ and summing over the indicated coordinates gives
$$
                  E^0_{ii}g+(-1)^k\sum_{j\in Z}E^0_{ij}s_{ij}g=0,        \tag{3}
$$
where $0$ indicates the first $a-2$ coordinates and $s_{ij}$ is the swap of slots. Moving to an unused label is exactly such a swap with the cofactor sign.

Apply the [tail projection and compression](../double-matchings/Proof.md#8-keeping-track-of-the-two-unused-coordinates). In detail, at an index with $g\ne0$ project to a nonzero component by the degree in the final two coordinates at each slot, maximizing the sum on $I$. The total in those coordinates is at most 19, so at least two leaves have tail degree zero. On their set $I_0$ the component retains $\det^{D+1}$. For $i\in I_0$ a term in (3) swapping with a positive tail degree at $j$ would require a larger sum on $I$ before the swap. Thus only zero-tail $j$ remain, the restricted transfers become full transfers and the diagonal term is $D+1$.

For each remaining $j$ the compression of $E_{ij}s_{ij}$ to this determinant space has absolute value at most one on each type. As computed in the cited projection argument its magnitude on the interlacing type indexed by $m$ is
$$
                     (m+l)/\binom{m+l}{l-1}\le 1,\qquad l=|I_0|\ge2.
$$
Taking the inner product with the component gives $D+1\le |Z|=D-1$, a contradiction.

## 7. From doubled edges to cycles

If $c$ has degree at least 23 and lies on a cycle, that cycle is even by the residual graph restriction. Retain its edges and any 21 additional edges at $c$. Expand the cycle by the degree-two pairing formula. Terms containing a triangle vanish with the fixed $P$ after enough doubled pairs are supplied. In each remaining term $c$ is in a doubled edge. Forget the other pairs in the expansion, keeping the additional 21 edges. If one of them repeats the neighbor in the doubled edge, use the tripled-edge exclusion. Otherwise Section 4 excludes any other repeated neighbor, and Section 6 excludes 21 distinct leaves. Since a sum of finitely many nonpersistent products is nonpersistent, this proves Theorem 1. $\square$
