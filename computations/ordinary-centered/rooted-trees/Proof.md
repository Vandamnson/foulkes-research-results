# Trees in components containing a cycle

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. A total bound

Use the [setting and definition of survival](../large-stars/Proof.md#1-a-bound-counting-all-incident-edges). Thus we consider a sequence of failures of the ordinary comparison at $b=a+1$ with $a\to\infty$ and $\lambda_{a-2}\to\infty$. Choose nonzero letter highest vectors $F$ of type $\lambda$ in the kernel of $M=\operatorname{Av}_{a+1}\prod_j E_{uj}$ on symmetric inputs of degree $b$ per slot. Here $E_{ij}=z_i\cdot\partial_{z_j}$ and $u$ is the new slot. Write $[ij]$ for the signed determinant differential on the first $a-2$ coordinates omitting slots $i,j$. A product is persistent if for every fixed number of added doubled edges on disjoint fresh pairs it acts nontrivially on $F$ infinitely often. Take the maximum number $p\le2$ of disjoint factors
$$
 [ij][jk][ki]\qquad\text{or}\qquad [ij]^2[kl]^2-[ik]^2[jl]^2
$$
with persistent product. A finite graph survives if its product is persistent together with some such maximizing product $P$ on separate labels. Here and throughout, a doubled edge is a cycle.

**Theorem 1.** Let $H$ consist of all connected components containing a cycle in a surviving graph. Then
$$
                 \sum_{v\in H}(\deg_H(v)-2)_+\le20.                     \tag{1}
$$
If two cycles meet at $c$, the sum is at most 17, and $c$ is the only possible vertex of degree above two anywhere in $H$.

In particular $H$ has at most 20 leaves, and at most 40 of its vertices have degree different from two. All trees attached to the cycles are included, regardless of depth. This extends the [bound at a single cycle vertex](../large-stars/Proof.md#1-a-bound-counting-all-incident-edges). It gives no bound for separate components containing no cycle.

We first bound the total number of edges out of any matching of doubled edges. Two local bracket identities will then move arbitrary branching in $H$ onto such a matching.

## 2. Edges out of a doubled matching

Let $S$ be covered by a matching of doubled edges, with product $Q$. Call members of $S$ roots and consider $q$ additional edges $[c_i x_i]$ with $c_i\in S$, $x_i\notin S$. We claim that

* if two roots occur among the $c_i$, all $x_i$ must be distinct for survival,
* a repeated $x_i$ forces $q\le17$,
* in every case $q\le20$.

We work with the [residual relations](../common-receiver/Proof.md#6-a-residual-family-with-equal-pairings), always reserving sufficiently many further doubled edges for exclusions. We can rearrange $Q$ into any matching on the same labels. For $c,d$ distinct in $S$, $Q[cd]=0$ in this calculation, by matching them and using the [tripled edge exclusion](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two). Consequently
$$
                      Q[cx][dy]=Q[cy][dx]
$$
by the binary Plücker relation. This is immediate for equal roots too. Thus one can permute the outside endpoints arbitrarily with no sign, keeping the orientations from the roots. If an endpoint occurs twice and there are two active roots, assign those occurrences to distinct roots $c,d$ and match $c,d$ together. The product contains a triangle. With one active root use [the repeated-neighbor exclusion](../large-stars/Proof.md#4-an-additional-repeated-neighbor) for $q\ge18$, forgetting unused doubled pairs. This proves the first two assertions.

For the last assertion it suffices to treat 21 distinct outside leaves. We give the details of the extension to different roots. Use the [private blocks](../large-stars/Proof.md#2-a-block-supplying-a-doubled-edge) in the output rule on $MF=0$. Produce $Q$ in groups of three doubled edges, adding fresh pairs to complete the last group. Use one block per factor of $P$ with its extra pair, and sufficiently many further private blocks of three pairs. Let $B$ be all block labels, so the number of block triples is $|B|$. At a receiver outside these blocks all block labels are occupied by internal choices. Each further triple $[c_i x y]$ thus acts as the edge $xy$ of the single-root construction, with its resulting bracket oriented from $c_i$.

A receiver in any block of $Q$ or in the further private blocks is excluded by the internal degrees $(3,3,2,2,2)$ with $P$ intact. For a receiver in a block of $P$, the internal calculation in the cited argument supplies a replacement factor. We may discard other factors on the labels of that block and test the retained graph with the replacement. All roots are then still occupied. These assertions use only internal triples in the hit block. They apply also if one of its labels occurs in an extra triple. Reserve enough untouched blocks for every exclusion used below. There are finitely many patterns up to permutation, including the possible hit blocks, so we may fix their number before letting $a$ grow.

### 2.1. One leaf moved into P

We first exclude persistence together with $P$ for 20 distinct outside leaves and one extra edge $[c_*t]$ to a label $t$ in an actual factor of $P$. The roots of the 21 edges may be any members of $S$. Let $g$ include all the indicated products and additional pairs. Write $k=|B|+21$, $D=b-k$, $I$ for the 20 leaves and $Z$ for old labels of degree $D$ in $g$, so $|Z|=D$. For either of the following tests use one root per edge, in any order.

1. Join $u$ to three specified leaves. Pair the rest by double edges, first inserting one spare leaf into one arm as a subdivision if the number left is odd. Use $[c_*t z]$ for any $z\in Z$.
2. Join $u$ to two specified leaves with the same convention on the rest. Use $[c_*t u]$.

Every receiver different from $u$ with all roots occupied leaves at least two occurrences of $u$ among the outside ends. In the first test at most one of the three ordinary occurrences is chosen. In the second, if one of the two ordinary occurrences is chosen, $u$ cannot be chosen in the extra triple. This triple must then give $[c_*u]$ if the assignment exists, even when $t$ is the receiver. We retain at least 20 edges out of the matching, including both occurrences of $u$, after discarding any edge meeting a hit block of $P$. This is excluded by the first two assertions.

At $u$ the extra triple gives $[c_*t]$, consuming $z$ in test 1. Both ends of each double edge have to be chosen. A subdivision must be chosen, since otherwise it would be repeated. These assignments give exactly the desired derivative up to an overall nonzero scalar. Indeed the two possible orders on a double edge have equal Laplace signs and give equal products by the endpoint exchange. This also justifies arbitrary assignments of the roots. The donors are the specified leaves and $Z\setminus\{z\}$ or $Z$, respectively. We have obtained both lines of [the elementary transfer consequence](../large-stars/Proof.md#3-an-elementary-transfer-consequence) with $e=1$, which forces $g=0$ eventually. Its permutation hypothesis on the leaves follows from the same endpoint exchange and the sign twist of the $k$ cofactors.

### 2.2. All 21 leaves outside

Now take $I$ with 21 labels and $|Z|=D-1$. Use three arms as in test 1 with no extra triple. Exactly as above, receivers other than $u$ are excluded, and we obtain the first transfer identity with $e=0$. Thus $g$ transforms by $\det^{D+1}$ on $I$. For each $i$ in $I$ apply the cofactor relation with all factors except $[c_i i]$ fixed,
$$
                  \sum_j \partial_{(z_j)_v}[c_i j]=0,\qquad v\le a-2 .
$$
A move to another leaf gives a repetition. Moving to a root or an endpoint of any other doubled pair gives a loop or joins two labels of the enlarged doubled matching. A move to a label in $P$ is excluded by Section 2.1. We may use a fixed extra reserve for losing one padding pair. Thus, with superscript $0$ restricting transfers to the first $a-2$ letter coordinates and $s_{ij}$ the swap,
$$
                  E^0_{ii} g+(-1)^k\sum_{j\in Z}E^0_{ij}s_{ij}g=0 .
$$
The [tail projection and compression](../large-stars/Proof.md#6-only-singleton-neighbors-outside-the-block) applies unchanged. A nonzero component maximizing the total tail degree on $I$ has at least two leaves with zero tail degree since the total is at most 19. On those leaves the determinant character persists. After projection and pairing with the component, the diagonal contributes $D+1$ per unit squared norm and each remaining term has magnitude at most one per unit squared norm. This gives $D+1\le D-1$. It proves the last assertion.

## 3. Shortening a path and moving a branch

The following two identities hold with the residual relations. Within either display take all named labels distinct. Additional bracket factors, possibly on the same labels, are allowed.
$$
 [cd]^2[cx][xw][wy]=-\tfrac12[cd]^2[xw]^2[cy],                          \tag{2}
$$
$$
 [cd]^2[cx][xy][xz][ab]^2=[cd]^2[xb]^2[cy][xa][az].                     \tag{3}
$$
Here $a,b$ in (3) are local labels on a fresh pair.

We supply a finite exact certificate in [straighten.py](straighten.py). For clarity the entire calculation works as follows.

* For (2) use labels $c,d,x,w,y$ of degrees $(3,2,2,2,1)$, and for (3) use $c,d,x,y,z,a,b$ of degrees $(3,2,3,1,1,2,2)$.
* Form all products of a triangle or a difference of squared pairings times bracket monomials of the remaining multidegree. For each four-set subtract each of the other two pairings from the first. To enumerate monomials take the first nonzero remaining degree and pair one occurrence with every possible other nonzero degree in turn, then recurse.
* Replace $[ij]$ by $t_i-t_j$ and use the integer coefficient vector. This substitution is injective on the fixed multidegree by rehomogenization of each column. Gaussian elimination over the rationals gives ranks 4 and 24, respectively. Reducing the left side minus the indicated multiple of the right side gives zero in both cases. The coefficient of $\prod t_i$ is nonzero on each side, checking the scale.

For a surviving product containing the left side, we may therefore pass to the right side. In (3) the fresh doubled pair may be supplied at will. More explicitly, if the new product failed to persist with $P$, add enough fresh doubled edges both for that failure and for the residual relations. The old product, including the one auxiliary pair in (3), would fail the defining persistence test.

## 4. From all cycles to a rooted forest

By the [residual graph restriction](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two), after deleting attached trees the remaining components are disjoint even cycles, except that several cycles may meet at one common vertex $c$. Deletion of leaves preserves the cycles, and the deleted edges form trees directed away from them. Expand each cycle separately into pairings of squared brackets by the degree-two formula in the cited argument. A triangle term vanishes. At least one product of pairings must survive with the same $P$ since the expansion is finite.

With disjoint cycles the resulting doubled matching covers all original cycle vertices. When $m\ge2$ cycles meet at $c$, keep one of their pairs incident to $c$. For every other such pair $[cw]^2$ take a fresh pair $[rs]^2$ and switch
$$
                     [cw]^2[rs]^2=[cr]^2[ws]^2.
$$
Put $[ws]^2$ in the matching, keeping $[cr]^2$ outside it. Thus the matching still covers **every original cycle vertex**. Each of the $m-1$ additional pairs now joins $c$ to its own fresh label, used nowhere else. Keep these edges separate from the forest for the rest of the argument.

In the forest start at any root $c'$ covered by the matching. Use (2) on a path of three outward edges from $c'$, taking $d$ to be its mate. This replaces that path by one edge to its last vertex and adds its two internal vertices to the matching. Subtrees at either of them remain attached to their new roots. The forest loses two edges. Repeat until every path has length at most two.

For a nonroot $x$ adjacent to a root and having two or more children, take two of them $y,z$ and use (3). The new edges in the forest are from the original root to $y$ and from the new root $x$ through $a$ to $z$. Other children of $x$ retain their edges. The vertex $b$ is the new mate of $x$. Every path still has length at most two. This operation removes one branching vertex outside the matching without creating any other such vertex. It therefore terminates.

Throughout these steps every original degree after the cycle expansion is unchanged, and each auxiliary vertex has degree two when its full set of edges is counted. At the end, outside the doubled matching we have only

* paths of length one or two from roots, mutually disjoint away from their roots,
* in the shared-vertex case, the extra $m-1$ pairs from $c$ to their distinct private labels.

Every vertex of degree above two is now in the matching. Its degree beyond two is counted exactly by the first edges of the paths and both edges of the extra pairs at that root. Forgetting second edges of the paths gives precisely the situation of Section 2, with
$$
                   q=\sum_{v\in H}(\deg_H(v)-2)_+ .
$$
This proves (1). With a shared vertex there is a repeated outside endpoint, so $q\le17$ and only $c$ can contribute. A connected component with a cycle has at least as many edges as vertices, hence at most as many leaves as its sum in (1). This proves all assertions. $\square$
