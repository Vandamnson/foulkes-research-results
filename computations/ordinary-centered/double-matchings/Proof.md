# Disjoint double edges are necessary

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b=a+1$ and take $a$ letter coordinates on each of $a$ vector arguments. On symmetric polynomials of degree $b$ per argument set
$$
         E_{ij}=z_i\cdot\partial_{z_j},\qquad
         M F=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj} F
$$
with a new argument $u$. Write $[ij]=D_{ij}$ for the determinant derivative on the first $a-2$ letter coordinates and all slots except $i,j$, in increasing order $L$ with sign given by the permutation $(i,j,L)$. These operators satisfy the binary bracket identities. For a graph $G$ let $f_G$ be the product on its edges applied to $F$, without projection. Edge orientations specify signs.

**Theorem 1.** Take any sequence of nonzero letter highest vectors $F\in\ker M$ of types $\lambda\vdash ab$ with
$$
   a\to\infty,\quad \lambda_{a-2}\to\infty,\quad
   \lambda_{a-1}=O(1),\quad
   \#\{i\le a:\lambda_i\ne b\}\to\infty .
$$
For each fixed $N$ one eventually has
$$
              \left(\prod_{i=1}^N D_{2i-1,2i}^2\right)F\ne0 .              \tag{1}
$$

In particular (1) is necessary along any sequence of failures of the ordinary comparison
$[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$ with $b=a+1$ and $\lambda_{a-2}\to\infty$. Indeed the hypotheses for kernel vectors hold there as in the [repeated-label theorem](../many-repetitions/Proof.md#1-statement). This reduces the three tests in its Corollary 2 to the single test (1). The case of surviving double edges remains to be handled.

## 2. A bounded set meeting edges between repeated labels

Suppose (1) fails along a subsequence for some fixed $N$. Use the [family and identities](../many-repetitions/Proof.md#2-a-family-of-nonvanishing-products) of the repeated-label argument on this subsequence. Thus $\mathcal A$ consists of finite graphs $G$ with $f_G\ne0$ infinitely often, up to relabeling. It is closed under taking subgraphs. In any fixed bracket identity on a member at least one summand of an expansion stays in $\mathcal A$. Also any one endpoint of an edge can be moved to some different label, old or fresh, staying in $\mathcal A$. This last fact follows from
$$
                      \sum_t \partial_{(z_t)_c}[tj]=0                   \tag{2}
$$
for every $c\le a-2$, using that a slot degree tends to infinity while the total degree in the last two letter coordinates stays bounded. For fixed graph sizes only finitely many graphs occur up to relabeling, so one can exclude all the nonmembers simultaneously sufficiently far along the subsequence.

Call vertices of degree at least two repeated. We first show that in every graph of $\mathcal A$, some set of at most $22N$ vertices meets every edge joining two repeated vertices.

Here is the identity we need. Consider
$$
             L(c,x,y,d)=[cx][xy][yd].
$$
Write $L'$ for the same expression with $x,y$ exchanged. Then
$$
        L+L'=-[cd][xy]^2,\qquad
        L-L'=T(c+d,x,y)-T(c,x,y)-T(d,x,y),
        \qquad T(v,x,y)=[vx][xy][yv].
$$
The sums of labels refer to sums of binary vectors in a bracket identity. For two triangles one has
$$
     2 T(v,x,y)T(w,s,t)=
             \det\big([ij]^2\big)_{i\in(v,x,y),\ j\in(w,s,t)} .
$$
Indeed the pairing on binary squares has matrix with entries $1,-2,1$ on the opposite diagonal in the coordinates $(p^2,pq,q^2)$, zero elsewhere. The determinant of the rows of three squares is the corresponding $T$. Thus the product $L(c,x,y,d)L(e,s,t,f)$ is a sum of multiples of squared brackets on the four central vertices $x,y,s,t$. For the alternating parts, every determinant term pairs at least one of $x,y$ with one of $s,t$. After expanding the other factors we have ordinary products of brackets. Outer labels may coincide.

Take a matching on repeated vertices of size at least $11N$. If at least $N$ of its edges have parallel copies we are done by contradiction. Otherwise there remain at least $10N$ single edges. For each choose an additional edge at each end, giving a path as in $L$, possibly closing into a triangle. Record an arrow to another matching edge if an outer label is one of its two central labels. There are at most two outgoing arrows per edge. In each induced subgraph the undirected average degree is at most four. Greedy deletion of a vertex of degree at most four and its neighbors gives at least $2N$ selected edges with no arrows between them. Their paths use distinct edge occurrences. Apply the identity to $N$ pairs of paths simultaneously. Every term contains $N$ disjoint doubled edges, which is impossible in $\mathcal A$. This bounds the matching size, and both endpoints of a maximal matching give the asserted set.

## 3. The extremal counts

For a graph of $k$ edges with $h$ repeated vertices put
$$
                             r=2h-k .
$$
By Section 2 this integer is bounded above by $44N$, since all incidences at repeated vertices outside the meeting set use distinct edges. Let $r_*$ be the largest value attained at arbitrarily large orders in $\mathcal A$. It exists and is nonnegative. Indeed by the [three tests](../many-repetitions/Proof.md#7-three-tests-of-prescribed-order), one of two patterns must occur at arbitrarily large orders in $\mathcal A$, either doubled edges with a common center or disjoint two-edge stars. They give $r=2$ and $r=0$ respectively.

There is a fixed $K$ above which all members satisfy $r\le r_*$. Consider members with $r=r_*$ and $k$ sufficiently large above $K$.

1. Every edge meets a degree-two vertex. Deleting an edge violating this condition keeps $h$ and raises $r$.
2. Call vertices of degree one or at least three terminals. Any two terminal incidences on edges $[cx],[dy]$ can be exchanged. Indeed
$$
                       [cx][dy]-[cy][dx]=[cd][xy].
$$
The last term has the same degrees and contains an edge between terminals, so is zero eventually by step 1. Identical labels or equal neighbors require no identity. Therefore every permutation of terminal incidences stays in the family.

Call terminals of degree at least three hubs. Use $p$ for their number, $t$ for the number of vertices of degree two, $\ell$ for the number of leaves (degree one), and $m$ for the number of edges joining two degree-two vertices. Then
$$
           h=t+p,\qquad 2t=k+m,\qquad r_*=2p+m .
$$
In particular $p,m$ are bounded. Take $p$ largest at arbitrarily large orders with $r=r_*$. Then $m$ is fixed too. All sufficiently large members having $r=r_*$ have at most $p$ hubs. Write $T=t-m$. There are $2T$ terminal incidences, and all but a bounded number of degree-two vertices have two terminal neighbors.

## 4. Three choices of large graphs

We select graphs in $\mathcal A$ with the chosen $r_*,p$ and $k\to\infty$. In this and the next two sections limits in $k$ select **finite patterns**. Each fixed pattern is used at arbitrarily large $a$ in the original sequence. We give the choices explicitly to specify which competing terms may be excluded.

**Case 1.** Suppose there is a sequence where $\ell$ and some hub degree both tend to infinity. Among such sequences take the largest number $q$ of hub degrees simultaneously tending to infinity. Call those $q$ hubs large, and the remaining $s=p-q$ hubs small. The degrees of the small hubs are bounded uniformly when $\ell$ and the $q$ large degrees are sufficiently large. Otherwise a diagonal choice adds one more large hub. Maximize the total small degree attained with these growth conditions.

We may further assume that the sum of large degrees is $o(\ell)$. In fact trim the terminal incidences at the large hubs to a common size tending to infinity and at most $\sqrt{\ell}$, allowing a change of one for parity. Take the common size at most the least large degree minus one. The number to remove is even. By terminal exchange we may put these incidences in pairs on degree-two vertices with two terminal neighbors. There are enough such vertices, since at most $2m$ of the degree-two vertices meet an internal edge and $\ell$ tends to infinity. Delete these two-edge stars, leaving every hub large that was large. The value of $r$ and all small degrees stay unchanged. Thus $\ell=2T-o(T)$.

**Case 2.** Suppose Case 1 is unavailable but unbounded $\ell$ is possible. All hub degrees are then uniformly bounded at sufficiently large $\ell$. Use $q=0$, $s=p$, and maximize the total hub degree attained at arbitrarily large $\ell$. Here $\ell=2T-O(1)$.

**Case 3.** Suppose $\ell$ is bounded. Maximize $q$ as in Case 1, this time with no requirement on $\ell$. Since $2T\to\infty$ there is at least one large hub. Again there is a uniform bound on the $s=p-q$ small degrees when the $q$ large degrees are sufficiently large. Maximize $\ell$ and then the total small degree under these growth conditions. In fact $q\ge2$. If there were just one large hub, move one endpoint away from it by (2). A destination at a leaf raises $h$, a degree-two vertex raises $p$, a fresh label raises $\ell$, and a small hub raises the total small degree. These are all impossible for sufficiently large patterns.

In every case we may use the stated extrema for alterations of bounded size preserving the growth conditions. More precisely, if there were violations for arbitrarily large patterns in the selected sequence, taking these altered graphs gives the forbidden sequence in the definition of the corresponding maximum. The preliminary maxima of $r,p$ apply at all sufficiently large orders regardless of the growth conditions.

## 5. Constructing the triples

Fix a sufficiently large pattern as above, with derivative $g$. Write $X$ for the $t$ vertices of degree two, $I$ for the leaves, and $Z$ for all unused old slots. Let $Y=X\cup\{u\}$. We will make $k=2t-m$ triples for the [output rule](../many-repetitions/Proof.md#2-a-family-of-nonvanishing-products). In that rule a receiver discards itself from each triple containing it. Each remaining triple must choose one label, with all choices distinct. Removing that label leaves an old bracket. Unchosen old labels donate once each to the receiver. In particular every old graph degree equals the triple degree minus the indicator of being chosen.

Our triples have three forms, where an outside entry means any label outside $Y$.
$$
\begin{array}{c|c|r}
   &\text{entries}&\text{number}\\ \hline
 A &\text{three in }Y&m\\
 B &\text{two in }Y,\ \text{one outside}&T+3\\
 C &\text{one in }Y,\ \text{two outside}&T-3
\end{array}
$$
Every member of $Y$ will have triple degree three. The desired receiver is $u$. For this receiver, a mark means an old label intended to be chosen once.

### 5.1. The entries in Y

For the $m$ edges $[xy]$ inside $X$, make the triples $[xyw]$ of form $A$, using distinct $w$ in $X$ away from the internal edges. We intend to choose the $w$'s. On the remaining $T$ vertices of $X$ make the following graph of pairs for $B$.

* For each vertex meeting an internal edge use a separate pair of spare vertices, doubled, and join the given vertex to one of the pair by a single edge.
* Take three further disjoint doubled pairs and add one edge from each pair to $u$.
* On the remaining vertices use disjoint doubled pairs, attaching one remaining vertex by a single edge to one pair if their total number is odd.

Here spare vertices are drawn from the $T$ vertices away from the internal edges. Their number tends to infinity since $m$ is fixed. Every pair occurrence becomes a triple of form $B$. There are $T+3$ such triples. No member of $Y$ is used more than three times so far. Complete the degree to three on every member of $Y$ by entries of form $C$, one such entry per triple. This uses exactly $T-3$ entries, none at $u$.

### 5.2. The outside entries

Use the $2T$ original terminal incidences, together with $T-3$ extra entries for marks. These marks and the $T-3$ triples of form $C$ correspond bijectively. Each $C$ has its mark and an original terminal incidence.

* Mark each small hub in its own $C$. Use as its partner an original incidence of a large hub when $q>0$, and a leaf otherwise.
* Mark $L=\min(\ell,T-3-s)$ distinct leaves. The original incidence of each goes in $B$, with the extra mark in $C$. In Cases 1 and 2 any set of $L$ leaves can be used. The partners in these $C$ triples will come from the other original incidences.
* The remaining $T-3-s-L$ marks, needed only in Case 3, are on distinct new labels from $Z$. Give each such mark a large hub as partner in $C$.

Use separate original incidences for all partners. Put the other original incidences into $B$. Impose one additional condition at each hub, small or large. Reserve three original incidences of that hub. Each reserved incidence goes either directly in $B$, or in a $C$ opposite a marked leaf, in which case associate it with the $B$ containing that leaf. The resulting $3p$ designated $B$ pairs must have pairwise disjoint endpoints in $X$ outside all $A$ triples.

These assignments are possible. In Cases 1 and 2 there are arbitrarily many marked leaves. Use three of their $C$ partners per hub for the reservations. This leaves enough original incidences for the small-hub partners, since a large hub has unbounded degree and in Case 2 there are arbitrarily many unmarked leaves. Fill the other $C$ partners arbitrarily from unused original incidences, then fill $B$ with the remaining incidences, including the $L$ designated original leaf incidences. In Case 3 use the reservations directly in $B$. All leaves are marked and use $B$ for their original incidences. The large hubs have $2T-O(1)$ original incidences altogether, enough for all $C$ partners even after the reservations. For all three cases the spare doubled pairs of Section 5.1 suffice for the $3p$ designated pairs, using just one edge of each. The two outside entries of each $C$ are distinct by construction. For these allocations we can, for example, take $T\ge 6m+6p+10$ to provide the auxiliary pairs, in addition to the stated conditions on the numbers of leaves and hub incidences. The total number of marks, including all $X$, is $t+T-3=k-3$.

## 6. Receiver and coefficient

Every hub has triple degree at least four, since small hubs are marked. Marked leaves have degree two. Other outside entries have degree at most one, except for the hubs. There are $h+1$ labels of triple degree at least three, namely $Y$ and the hubs. If a receiver is outside this list, the old graph has too many repeated vertices. For a receiver inside the list, the other $h$ are repeated. Thus every marked leaf must be chosen. All these deductions about surviving graphs use Section 3 at order $k$.

Suppose the receiver is a hub. For its three designated $B$ pairs, the resulting brackets must join their two $Y$ entries. For direct reservations this is the receiver rule. For indirect ones the marked leaf cannot be chosen at the $C$ containing the receiver, so must be chosen in its $B$. We also have $m$ brackets on $Y$ from $A$. All of $Y$ have degree two or three in the old graph. At least $p-1$ hubs remain outside $Y$, so at most one member of $Y$ can have degree three.

* With none, the old graph has $p-1$ hubs and exactly $m+2$ edges between degree-two vertices by Section 3. We have just forced at least $m+3$.
* With one, the old graph has $p$ hubs and exactly $m$ such edges. Of the $m+3$ forced brackets, the new hub can meet at most two. Indeed the three designated pairs are disjoint outside the $A$ entries, and a vertex in $A$ occurs there at most twice. This again gives too many edges.

Hence the receiver is in $Y$. Now all $p$ hubs remain. Each other member of $Y$ must have old degree two, and every marked leaf is chosen. The $m$ brackets of form $A$ use the entire allowance of edges between degree-two vertices. Thus every $B$ drops a member of $Y$, and every $C$ drops an outside label since edges between terminals are excluded. A receiver other than $u$ misses two of the three doubled pairs with their edges to $u$. In each such group the doubled pair consumes its two vertices and the edge to $u$ must choose $u$. These choices cannot be distinct. This leaves only receiver $u$.

In $B$ the doubled pairs consume their endpoints, and the attached edges away from $u$ must choose the attached vertices. Consequently all $T$ labels of $X$ outside the $w$'s have been chosen, so every $A$ chooses its $w$. The $C$ triples with marked leaves must choose those leaves. If in Case 3 a new zero label is left unchosen, it becomes a leaf, increasing $\ell$. This is excluded since all original leaves still have degree one. The other $C$ triples must choose the small hubs as prescribed. A change would increase the total small degree in Cases 1 and 3, or the total hub degree in Case 2. These changes preserve the respective growth conditions since only boundedly many original hubs can be chosen. This proves all the required choices.

For each doubled pair of $B$, with outside entries $c,d$, the two possible orders give
$$
                     -[xc][yd]-[xd][yc]
$$
up to a single common sign by Laplace expansion. This also holds for $c=d$. By terminal exchange the two products have the same value with the other factors fixed. At the end the numbers of terminal incidences at each member of $X$ and at each terminal are as prescribed, and the internal brackets are unchanged. Terminal exchange therefore gives the desired derivative $g$, times a nonzero scalar. All these equalities hold for sufficiently large sequence indices with the chosen pattern fixed.

## 7. Consequences of the transfers

Write $D=b-k$. The output rule on $MF=0$ now gives
$$
                        \prod_{j\in J} E_{uj}g=0,\qquad |J|=D+2,          \tag{3}
$$
where $J$ consists of the large hubs, unmarked leaves and unmarked zero positions. Indeed $a-(k-3)=D+2$. Slot degrees are $D$ at zero positions, $D+1$ at leaves and at least $D+3$ at large hubs. Each transfer is injective if the donor degree exceeds the current degree of $u$, by adjunction in the factorial metric.

In Case 3, $q\ge2$, so taking the large hubs last and the other donors first makes all transfers strict. In Cases 1 and 2,
$$
              h+\ell-k=\ell+p-T\longrightarrow\infty .
$$
Thus $|Z|=a-h-\ell\le D$. In Case 1 take the zero positions first, then leaves and finally the $q\ge1$ large hubs. Every step is strict again. Both cases with large hubs force $g=0$, impossible by membership in $\mathcal A$.

In the second case there are $D+2$ donors, all zeros and unmarked leaves. Take distinct $i,j$ in $I$. Use as common first donors all $Z$ followed by all but one of the required leaf donors, avoiding $i,j$. This is possible since the $L$ marked leaves can be arbitrary and $L$ tends to infinity. Every such transfer is injective since the slot donating has higher degree than the current degree of $u$, by adjunction in the factorial metric. Slot $u$ now has degree $D+1$. For the last donor we can take $i$ or $j$ in (3). At equal degrees the two directions have equal norm on a vector, by their commutator. Thus on the result of the common transfers both directions vanish for either last donor. Commuting $E_{iu}$ with $E_{uj}$ and cancelling the common injective transfers gives $E_{ij}g=0$. This holds for all $i\ne j$ in $I$. Therefore on $I$ the group acts on $g$ by $\det^{D+1}$.

## 8. Keeping track of the two unused coordinates

We are still in the second case. Take a fixed pattern sufficiently far out that $\ell\ge2+\lambda_{a-1}+\lambda_a$ along the original subsequence. Take an index sufficiently large for all preceding exclusions and such that $g\ne0$. Such indices exist by membership in $\mathcal A$.

For a leaf $i$ with edge $[ix]$, apply (2) with the other factors fixed. Moving this leaf to another leaf raises $h$. Moving to a degree-two vertex gives a loop or raises the number of hubs. Moving to a hub increases the total hub degree. These possibilities all give zero by the same extrema. Moving to $j\in Z$ gives $(-1)^k s_{ij}g$, with $s_{ij}$ the slot swap, since each cofactor has a sign twist. Multiply each identity by $(z_i)_c$ and sum over $c\le a-2$. Using the superscript $0$ for operators restricted to those coordinates gives
$$
                 E^0_{ii}g+(-1)^k\sum_{j\in Z}E^0_{ij}s_{ij}g=0 .             \tag{4}
$$

Decompose $g$ by degrees in the **last two coordinates together, separately at each slot**. Take a nonzero component $v$ for which the sum of these degrees over $I$ is maximal. Let $I_0,Z_0$ be the positions of tail degree zero in $I,Z$ for this component. There are at least two in $I_0$ by choice of $\ell$. On $I_0$ the projection to this component commutes with the general linear group there, since it requires total tail degree zero on that block and fixes data elsewhere. In particular $v$ transforms by $\det^{D+1}$ on $I_0$.

Take $i\in I_0$ and project (4) to this component. If $j\notin Z_0$ in the sum, a contributing component before the swap would have strictly larger total tail degree on $I$. This is impossible. For $j\in Z_0$ the component before the swap has the same tail data and the transfer can use all coordinates. Hence
$$
                      (D+1)v+(-1)^k\sum_{j\in Z_0} E_{ij}s_{ij}v=0.            \tag{5}
$$

Here is the norm estimate for (5), recalling the [determinant compression](../omission-blocks/Proof.md#5-a-bound-from-the-zero-slots). Put $l=|I_0|$. On $I_0\cup\{j\}$ the types incident with the determinant and the specified weight on $j$ are
$$
                   (D+1+m,(D+1)^{l-1},D-m),\quad 0\le m\le D,
$$
by interlacing, with multiplicity one for the restriction in each irreducible. Compress $E_{ij}s_{ij}$ to this determinant line in each type. Removing the $D-m$ full determinants changes only the sign. Compute in $l$ letters on
$\det(z_{I_0})^{m+1}(z_j)_1^m$. The determinant power has normalized density on slot $i$ scalar by unitary invariance, so we take the normalized trace on the degree-$(m+1)$ monomials at $i$, with the indicated pure power at $j$. The diagonal entries are $m+1$ on the first pure power and one on each monomial with $m$ first letters and a different final letter. All others vanish. The compression therefore has magnitude
$$
                 \frac{m+l}{\binom{m+l}{l-1}}\le1
$$
for $l\ge2$, by consecutive ratios starting at $m=0$. The metric may be taken to be the factorial metric throughout. Pairing (5) with $v$ now gives
$$
                 D+1\le |Z_0|\le a-h-\ell=D-1-(h+\ell-k)<D+1 .
$$
This contradiction proves (1). $\square$
