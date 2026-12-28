# Repeated labels in the two-omission transfer

Research draft of 28 December 2026, developed with OpenAI Codex. Over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b=a+1$. Consider the averaged transfer of one letter from each of $a$ old slots into a new slot $u$,
$$
           M F=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj} F,
             \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
Here $F$ is symmetric of degree $b$ in each old argument, with $a$ letter coordinates. Let $\lambda\vdash ab$ have at most $a$ rows, padded by zeros.

Take the first $a-2$ derivative coordinates and use $D_{ij}$ for the determinant derivative on all old columns except $i,j$, times the sign of $(i,j,L)$, with the remaining list $L$ increasing. A graph $G$ denotes the product of these operators on its oriented edges. We allow parallel edges. Put
$$
               f_G=\Big(\prod_{ij\in G}D_{ij}\Big) F .
$$
The derivative is unprojected. A vertex is repeated when its degree is at least two.

**Theorem 1.** Suppose we have a sequence with $a\to\infty$,
$$
  \lambda_{a-2}\longrightarrow\infty,\qquad
  \lambda_{a-1}=O(1),\qquad
  \#\{i\le a:\lambda_i\ne b\}\longrightarrow\infty .
$$
For each member take a nonzero letter highest vector $F$ of type $\lambda$ in $\ker M$. Then for every fixed $H$ there is a fixed order bound $K$ such that eventually there is a graph $G$ of at most $K$ edges, with **more than $H$ repeated vertices** and $f_G\ne0$.

The conclusion also holds along any sequence of failures of the ordinary comparison $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ at $b=a+1$ with $\lambda_{a-2}\to\infty$. Indeed each failure gives such a kernel vector. The [penultimate-row result](../singleton-zeros/Proof.md#1-the-comparison) forces $\lambda_{a-1}\le18$ eventually, and the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement) forces the number of rows different from $b$ to grow. This corollary depends on those earlier proofs. The kernel theorem itself uses neither asymptotic comparison.

The conclusion concerns multiplicities of labels in an omission graph. It does not bound the number of short rows of the diagram or give a resolution of the unrestricted conjecture.

## 2. A family of nonvanishing products

Suppose the conclusion fails for some $H$. Pass to a subsequence on which no product of order at most $n$ with more than $H$ repeated vertices survives on the $n$th member. Keep the finite graphs for which $f_G\ne0$ on infinitely many members of this subsequence. Call their collection $\mathcal A$. Vertices not used by an edge can be added or dropped. Labels can be changed injectively since $F$ is symmetric. The family is closed under taking subgraphs and all its elements have at most $H$ repeated vertices. A fixed graph outside the family gives zero eventually on the chosen sequence.

There is an element of each finite order. For fixed $k$ we eventually have $k\le\lambda_{a-2}-\lambda_{a-1}$. Use [detection for two omissions](../binary-omission-frames/Transfer.md#1-a-necessary-condition-on-the-kernel) with projection to $\lambda-(k^{a-2},0,0)$. For highest $F$ it suffices to use the specified first $a-2$ coordinates. In fact expanding the derivative form in coordinate minors, the sum on the first $a-2$ coordinates of any residual weight is at least the corresponding highest sum for the projected type. Equality is necessary and uses just the first $a-2$ coordinates in every factor. Nonvanishing after projection suffices. There are only finitely many graphs of order $k$ up to relabeling.

We will use the following two facts.

* Write $[ij]$ for a binary bracket. Every polynomial identity among such brackets holds for the $D_{ij}$ by exterior duality for the matrix of derivative symbols. In particular we may use
$$
                   [ij][xy]=[ix][jy]-[iy][jx].
$$
If the product on the left is in $\mathcal A$, some term on the right is too, with other factors unchanged.
* Given $G\in\mathcal A$ and an edge $[ij]$ of $G$, one can move its endpoint $i$ to some other label, old or fresh, keeping the product in $\mathcal A$. Indeed for each of the first $a-2$ letter coordinates $c$, the cofactor identity gives
$$
                     \sum_t \partial_{(z_t)_c}D_{tj}=0 .
$$
Apply this identity after the other derivatives. Some derivative in slot $i$ in these coordinates is nonzero when $f_G\ne0$ and $a$ is large. Its slot degree is at least $b-|G|$, whereas the total degree in the last two letter coordinates is the bounded number $\lambda_{a-1}+\lambda_a$. Thus some other term is nonzero. There are only finitely many options up to relabeling the fresh slot.

**The output rule.** Write $k$ triples on the $a+1$ labels, each indicating the three positions omitted by a determinant derivative of $MF$. Use the [triple rule](../binary-omission-frames/Transfer.md#2-three-disjoint-blocks). Select a receiver $r$. Every triple avoiding $r$ must choose a member, with all these choices distinct. The two remaining labels give a binary bracket. A triple containing $r$ gives the bracket on its other two labels. An old label of triple degree $c_i$ has resulting graph degree $c_i$ if unchosen and $c_i-1$ if chosen. The unchosen old labels donate once each to $r$ by $E_{ri}$. On distinguished receiver $u$ the signs, up to one overall sign per triple, are exactly the Laplace signs
$$
             [ijk]=t_i[jk]-t_j[ik]+t_k[ij].
$$
Thus when the chosen set $B$ is forced for $u$, its contribution is the coefficient of $\prod_{i\in B}t_i$ in the product of its avoiding triples, multiplied by the brackets from the other triples and followed by the remaining transfers. We use powers of the variables $t_i$ only to specify coefficients.

For a fixed test, one may discard all terms whose graphs are outside $\mathcal A$. They vanish simultaneously for sufficiently large members of the sequence, including under relabeling. The number of slot labels with no occurrences grows with $a$, but a receiver there gives only one further graph pattern up to relabeling. Whenever a construction below uses many spare vertices, their number is fixed before letting $a$ grow in this argument.

## 3. Unbounded support

Suppose at most $C$ vertices occur in graphs in $\mathcal A$. Take an arbitrarily large fixed even $k$ and a graph of that order with the largest possible support $S$, of size $s$. Let $p$ be the least even number at least $\max(8,s)$. For large enough $k$ a pair $[i,j]$ has multiplicity at least $p+4$, by the bound on $s$. Set aside $p$ of those copies. In two of them move the endpoint $i$, and in two others move $j$, by Section 2. Each move stays in $S$ by maximality and the untouched parallel edges. If $s=2$ the first move is already impossible. It leaves the support unchanged. In the selected $p$ brackets no vertex now has degree exceeding $p-2$. The other $k-p$ brackets still meet every member of $S$.

Adjoin $p-s$ new labels to $S$ to make a marked set $B$ of size $p$. Use the [squarefree coefficient theorem](../binary-omission-frames/Proof.md#1-the-coefficient-theorem) to supply the $p$ selected brackets by a linear combination of products of $p$ triples entirely in $B$, extracting the monomial on $B$. Use three untouched copies of $[i,j]$ as triples with $u$. Give every other bracket its own fresh third label, called a leaf. Thus each label of $S$ meets at least one leaf edge, requiring at most $k-p-3$ leaves. In the test there are exactly $k-p-3$ leaves and each label of $S$ has triple degree at least two.

A receiver outside $S\cup\{u\}$ leaves all of $S$ positive and makes $u$ positive. A receiver in $S$ leaves the others and $u$ positive and also leaves its incident leaf positive, since that leaf is unchosen. Both exceed the maximum support. For $u$ the first $p$ triples force all labels in $B$ and hence all leaves are forced. Varying new labels outside $S$, the graph after the four moves, still denoted $G$, satisfies
$$
             \prod_{j\in J} E_{uj} f_G=0\qquad
           (J\subseteq [a]\setminus S,\quad |J|=a-k+3).
$$
Here $f_G$ is symmetric on the complement of $S$ of degree $D=b-k$ per slot since $k$ is even. The number $a-s$ of those slots is at least $D+5$, and $a-k+3=D+2$. The [commutations on the zero positions](../singleton-zeros/Proof.md#3-a-graph-on-a-small-support) therefore give vanishing at odd $b$. At even $b$ they force $\det^D$ on some $a-s-2$ of those slots, on $f_G$ or after a transfer outside those slots. Each cofactor includes all these slots, twisting by their inverse determinant. Thus $F$ has a component of character $\det^b$ on $a-s-2$ positions, which forces at most $2s+4$ deviations from $b$ by interlacing. This too is impossible. The support in $\mathcal A$ is unbounded.

## 4. Two ways to enlarge a graph

We distinguish whether $\mathcal A$ contains arbitrarily large matchings. These are products of edges on disjoint pairs. In the first case we always allow ourselves a matching of arbitrarily many spare edges on fresh labels. In the second case no such matching is available.

In either case let $p$ be largest such that $\mathcal A$ contains $p$ disjoint stars of $N$ leaves each for every $N$, along with $N$ disjoint spare edges in the first case. Thus $p\le H$. In the second case $p\ge1$. Indeed by Section 3 the supports are unbounded. At most $H$ vertices are repeated, and an edge joining two singletons is isolated. With bounded matchings some repeated vertex must have arbitrarily many distinct singleton neighbors.

Use $P$ for these $p$ distinguished centers. Call a finite graph with these centers distinguished **extendible** if for every $N$ it remains in $\mathcal A$ on adding $N$ distinct new leaves at each center, together with $N$ new matching edges in the first case. The empty pattern is extendible. Any finite number of spare leaves or matching edges may be used in the pattern. In applying a fixed identity to an extendible product, some term remains extendible if the left side does. Indeed use the identity with arbitrarily large additions, pass to one option occurring for unbounded sizes and discard excess additions. This also applies to the endpoint move, where a spare leaf or a spare edge endpoint selected by the move becomes part of the fixed pattern. Conversely a finite collection of nonextendible patterns can be excluded simultaneously by keeping sufficiently many spare leaves and, in the first case, edges.

In a fixed pattern the vertices outside $P$ of degree at least two form a set $R$. Write $h=|R|$ and $q$ for their degree sum. Other positive vertices outside $P$ are singletons. The slots in $P$ can always be given large degree using spare leaves.

We will use the following signing and cancellation conventions in both cases. In a product of triples the label of degree three called $u$ is the intended receiver. Most labels to be chosen will be singletons of triple degree two. If one is left unchosen, it becomes repeated. An old repeated label $i$ in $R$ will have triple degree $v_i+1\ge3$, where $v_i$ denotes its graph degree. We arrange for a different singleton $j$ at each $i$ to have both of its occurrences in triples with $i$. If $i$ is the receiver, this $j$ is then unchosen, and repeated. In both cases below a receiver in $P$ can be discarded using many disjoint pairs of triples $[cxy]^2$ at each $c\in P$ with $x,y$ fresh. Such a receiver creates too many repeated vertices by giving $[xy]^2$ on every one of its pairs. At the desired receiver, when $c$ is not chosen, the two marks $x,y$ give a nonzero multiple of $[cx][cy]$.

We use the four-label identity that products on two disjoint pairs are spanned by the three choices of
$$
                    [ia][jb]+[ib][ja]                                   \tag{1}
$$
on those four positions with $i$ fixed and $j$ running over the others, up to the signs from orienting brackets. This is immediate from $[ij][ab]=[ia][jb]-[ib][ja]$ and the two-dimensional span on four distinct labels. For example if $U=[ia][jb]$ and $V=[ib][ja]$, the choice using $j$ gives $U+V$ and using $a$ gives $U-2V$. Formula (1) is the negative of the $t_i t_j$ coefficient of $[ija][ijb]$.

## 5. Arbitrarily large matchings

Suppose we are in the first case. The sum $q$ in extendible patterns is bounded. Otherwise some vertex outside $P$ has arbitrarily large degree. Split as many of its incident edges as desired against fresh matching edges, turning each into an edge to a fresh leaf and one further edge by the bracket identity. In every resulting term the chosen vertex has all the needed distinct neighbors. This would give $p+1$ stars along with the spare matching.

Maximize $h$ on extendible patterns, and then maximize $q$. Split every edge between vertices of $P\cup R$ against matching edges to obtain an extendible pattern in which every such vertex is joined only to leaves. Neither $h$ nor $q$ changes. Choose as many additional disjoint matching edges and leaves at each $c\in P$ as needed. Denote by $k$ the total number of edges, arranging $k$ odd, and put $D=b-k$. We will set aside the following brackets.

* At each $i\in R$ take one edge to a leaf and one fresh matching edge. On these four labels use (1), so that it suffices to recover each of the resulting products of sums. Each choice uses the two triples there with $i,j$ marked and $j$ its designated partner.
* For each $c\in P$ take a large even number of its added edges in pairs for the triples $[cxy]^2$ of Section 4. Use fresh labels differing for all these pairs, both $x,y$ marked.
* Use three more matching edges as triples containing $u$.

There remain $k'$ brackets, an even number as large as desired. Take any $k'$ of the singleton labels of the remaining brackets as marks. There are enough since the remaining brackets each have at least one singleton. In fact arbitrarily many spare matching edges can be left in this group. Use the coefficient theorem of Section 3 on these marks, with all other labels treated as outside. The marked degrees are one. The choices of marks here can be varied independently of the first groups. The full desired marked set has size $k-3$.

We check that the extractions used in this construction are forced. The triple degrees at $P$ are the original graph degrees, at $R$ they are the original degrees plus one, and at all other old slots they are two on marked singletons, one on unmarked singletons and zero elsewhere. A receiver in $P$ is excluded by the paired triples. For any other receiver, enough of those disjoint pairs at every center remain untouched that there are still arbitrarily many spare leaves there. Indeed away from that receiver and choices of a center, each pair forces the two leaf choices. A given center can only be chosen once.

There are also still arbitrarily many disjoint matching edges in any surviving term, in the following precise sense. Outside $P$ the resulting graph degrees are bounded, while the number of edges not meeting $P$ is at least $k$ minus the sum of the degrees at $P$, which grows by one per extra matching edge. If the graph belongs to $\mathcal A$, at most $H$ vertices outside $P$ can be repeated. Deleting the edges at these bounded-degree vertices leaves a large matching among the edges not meeting $P$.

Thus in testing $h$ and $q$ we may apply their extremal values for extendible patterns. To justify uniformity, let the added star sizes and matching sizes go to infinity. Any violating sequence in $\mathcal A$ has at most $H$ repeated labels and bounded degrees outside $P$. The portion on the repeated labels together with their neighbors uses only a bounded number of exceptional edges after the pure leaves at $P$ are dropped. Up to relabeling, a subsequence gives a fixed pattern with the violating $h$ or $q$ and arbitrarily many spare additions. That is impossible. This proves the exclusions for sufficiently large fixed choices, prior to taking $a$ large.

For a receiver other than $u$ and outside $P$, label $u$ becomes repeated. Each position in $R$ is still repeated unless itself the receiver, in which case its partner is repeated instead. This violates maximality of $h$. For receiver $u$ all marked singletons must be chosen, again by maximality of $h$. Each member of $R$ must also be chosen by maximality of $q$. This uses all $k-3$ marks. In particular the labels in $P$ are not chosen. The designated pairs at $R$ and the paired triples at $P$ must use their own marks since the other labels in them are not chosen. The remaining triples then supply exactly their own chosen set. This proves the required extraction, including when a label of $R$ occurs in later groups.

All the edge counts can be arranged together. Start with the fixed normalized pattern, add as many pairs at each center as needed and then choose the number of extra matching edges, changing it by one if necessary to make $k$ odd.

We have obtained, for each choice in (1) and every indicated set of final marks,
$$
                          \prod_{j\in J} E_{uj} f=0,\qquad |J|=D+2,       \tag{2}
$$
where $f$ uses the corresponding product of bracket sums and the untouched brackets. The set $J$ consists of the zero positions, all unmarked singletons and $P$. The zero slots have degree $D$, singletons have degree $D+1$, and the centers have degree at least $D+2$. There are at most $D$ zero slots, since the many extra matching edges make the support at least $k$.

If $p\ge1$, all transfers are strict when ordered by increasing donor degree. The last one uses a center. Thus $f=0$, by adjunction of opposite transfers in the factorial metric.

For $p=0$, take four labels on two remaining disjoint matching edges. For any two $i,j$ of the four we can take the last donor to be either $i$ or $j$ with all earlier donors fixed. Indeed these labels are free to be marked or unmarked in the last group and arbitrarily many matching edges are available. The first $D+1$ transfers, ordered as above, are strict. The final one is at equal degrees. Opposite transfers are adjoint and their squared norms agree at equal degrees. Thus on the result of the common strict steps both directions for the last choice vanish. Commuting through the receiver gives $E_{ij}$ and cancelling the common strict steps gives $E_{ij}f=0$. Hence permutations on the four labels act through a determinant character on $f$. This is impossible for a nonzero result. The four-label space of binary bracket pairings has no trivial or alternating constituent. Symmetrizing any pairing kills it by a swap inside one pair, and alternation vanishes in dimension two. The map to the derivatives intertwines permutations up to the common sign power $k$, which does not change this conclusion.

Applying the span assertion (1) recovers the original derivative as zero, a contradiction to extendibility.

## 6. Bounded matching size

We are in the second case, so $p\ge1$. Write $d$ for the number of edges with neither endpoint in $P$. This number is bounded on extendible patterns. Indeed, an unbounded number of such edges must give a vertex outside $P$ of unbounded degree in them, since both the matching size and the number of repeated vertices are bounded. Use a fresh leaf edge $[cx]$ at one $c\in P$ to split each of arbitrarily many such edges $[ij]$ by
$$
                      [ij][cx]=[ic][jx]-[ix][jc].
$$
The new leaf is attached to one of the boundedly many repeated vertices or to a singleton. To verify that we can produce a new large star, separate two cases. If arbitrarily many distinct singleton neighbors of some outside vertex occur already, use them directly. Otherwise the number of edges between repeated vertices outside $P$ must be unbounded. For those edges both possible attachments are to repeated vertices. Pigeonholing across those vertices produces the additional large star in every surviving term, with the stars at $P$ still available. Both alternatives contradict the choice of $p$.

Choose the maximum $d$. In fact $p\ge2$. If $P=\{c\}$, move the endpoint $c$ of an additional leaf edge $[cx]$ by Section 2. In any surviving term there is one more edge missing $P$. The endpoint move preserves extendibility for at least one choice as explained in Section 4. This contradicts maximality of $d$.

At this $d$, maximize $h$. Set $q_*=d+h+3$. If possible, choose any attained $q\ge q_*$. If this is impossible, take the largest attained $q<q_*$. Drop all edges internal to $P$. Split every edge on two vertices of $R$ using fresh center leaves as above. Each term preserves $d,h,q$. We can thus assume there are only edges from $P$ to $R$ or to singletons, from $R$ to singletons, and on isolated pairs of singletons.

Among these patterns at fixed $d,h,q$ maximize the number $m$ of isolated pairs. Drop any singletons joined directly to $P$, as these can be restored freely by extendibility. Call the pattern $G$, still allowing arbitrarily many additional leaves at all centers. If $x$ is the number of edges between $P$ and $R$, we have
$$
            q=x+d-m,\qquad B=q_*-q=3+m+h-x.                             \tag{3}
$$
Write $z_0$ for the number of $i\in R$ having no neighbor in $P$.

### 6.1. Assigning triples

We give a construction in which every triple has at most one member of $P$, and these members are always intended to be unchosen. Every $i\in R$ is marked. A mark is a label to be chosen exactly once. The other marks are on singletons or on new zero slots, according to (3). We explain the construction using brackets, allowing a nonzero overall scalar and terms eliminated by the extrema. In each of the next operations we can use additional fresh leaves at $P$.

1. For $i\in R$ with a neighbor $c\in P$ use one $[ci]$ and a fresh $[cj]$ for the double triple $[cij]^2$. This marks $i,j$. In particular the singleton $j$ has both occurrences at $i$.
2. There remain $x-h+z_0$ edges $[ci]$ with $i\in R$. Each may carry a mark on a separate label $y$ by the triple $[ciy]$. This supplies the old bracket $[ci]$ since $i$ is occupied already. We will also use some of these edges in triples $[ciu]$.
3. For each of the $z_0$ positions $i$ choose one of its edges $[iy]$ to a singleton. Take a fresh $[cj]$ and use $[ijc][ijy]$ with $i,j$ marked. Slot $y$ will either have been marked by step 2 or be left unmarked. This supplies $[iy][jc]$ up to a common sign, together with a term $[ic][jy]$. The latter has one more isolated pair and is excluded by the choice of $m$. Again $j$ occurs only with $i$.
4. For each isolated pair, take one additional center leaf to make the desired product $[xy][cz]$. On these three singleton labels one label, say $x$, will either have been marked at step 2 or be left unmarked. The other two are marked by using $[xyz][cyz]$. Their coefficient is a signed sum as in (1), pairing $y,z$ with $x,c$. By allowing the role of $x$ to be taken by any of the three singleton labels, these span the desired product. The chosen role also decides which label is used at step 2 when needed.
5. Use three triples containing $u$. Each can use an edge from step 2, or can be $[cuy]$ using a fresh unmarked singleton $y$.
6. For each remaining edge $[iy]$ from $R$ to a singleton use a fresh center leaf $[cz]$. The two triples $[iyz][cyz]$ mark $y,z$. Their coefficient supplies a nonzero multiple of $[iy][cz]$ modulo a term with an extra isolated pair, since $[iy][cz]-[iz][cy]=[ic][yz]$. Finally add as many pairs of triples at each center as desired, using $[cst]^2$ with fresh $s,t$, marking both at each pair.

For clarity about step 2, the requests are one each from steps 3 and 4 and three from step 5. There are $z_0+m+3$ requests. By (3) the available $x-h+z_0$ edges fall short of that count by $B$. If $B\ge0$, leave exactly $B$ requests without such an edge, using the unmarked-singleton option in each. If $B<0$, the extra $-B$ edges carry marks on new zero labels, one per edge. This gives each $R$ label and every marked singleton one extra occurrence relative to its desired graph degree. The distinguished receiver has degree three. Every operation uses as many triples as brackets, and all the initial and added brackets are accounted for. Their number is denoted by $k$. At receiver $u$ exactly $k-3$ labels are marked, since each triple avoiding $u$ has one prescribed mark in the coefficient calculation, with the two-triple groups sharing two marks.

### 6.2. Forced choices

As in Section 5 we can first make the number of spare pairs at each center sufficiently large to apply all the extrema simultaneously. Here outside the pure center leaves there are only boundedly many triples. At most one pair per center can use the choice of that center and one further pair can touch the receiver. Any surviving violation for arbitrarily large paddings would therefore give an extendible violating pattern on passing to a subsequence.

A receiver in $P$ gives too many repeated vertices. For any other receiver no center can be chosen. Each choice of a center increases $d$ by one, since every triple touching $P$ has just one center. All other triples supply one edge missing $P$. Thus the maximum $d$ applies. Now $u$ is the only possible receiver by maximality of $h$ and the designated partners at steps 1 and 3. Every marked singleton has to be chosen for the same reason.

If $B\le0$ there are only $k-3$ possible labels outside $P\cup\{u\}$ in the triples for the $k-3$ choices. All marks are forced. For $B>0$ leaving any member of $R$ unchosen increases $q$, excluded by the maximal choice in this case. Again all marks are forced. Extraction now works in the stated order. Step 1 occupies the designated pairs, step 2 consumes its assigned marks, and the remaining groups cannot reuse these labels. At step 3 the two choices within the pair are interchanged, and at step 6 the earlier marks on $R$ cannot be reused. Unmarked labels cannot be chosen. The terms with extra isolated pairs in steps 3 and 6 remain in the specified graph form, with $d,h,q$ unchanged. Several such substitutions increase $m$ additively. All are excluded.

The remaining derivative, including a product of sums from step 4, therefore satisfies (2). At least two donors are centers. The other donors have degrees at least $D=b-k$ and there are at most $D$ of them. Then take the centers in order, each of degree at least $D+2$. All steps are strict, so the derivative is zero. Varying the choices in step 4 spans the original product with its padding. Thus the chosen extendible pattern cannot persist. This final contradiction proves Theorem 1. $\square$

## 7. Three tests of prescribed order

The order in Theorem 1 can be eliminated if we specify the patterns.

**Corollary 2.** In the setting of Theorem 1, fix $N\ge1$. Eventually at least one of the following three operators of order $2N$ has nonzero value on $F$.
$$
  \prod_{i=1}^N D_{x_i y_i}^2,\qquad
  \prod_{i=1}^N D_{c x_i}^2,\qquad
  \prod_{i=1}^N D_{x_i y_i}D_{x_i z_i}.
$$
All displayed labels are distinct except for the explicit repetitions, including the shared label $c$ in the second test. Their particular names are immaterial.

Suppose on a subsequence all three tests vanish. By Theorem 1 we can find nonzero products with arbitrarily many repeated vertices. At each such vertex choose two incident edges. We can select arbitrarily many of these small graphs whose vertex sets have a common pairwise intersection and are disjoint outside it. Here is an elementary justification. Pass to a common set size two or three, discarding duplicate sets, of multiplicity at most three. If we cannot get a prescribed number of disjoint sets, a maximal disjoint family has bounded union meeting every set. One vertex then occurs in arbitrarily many sets. Remove it from that subfamily and induct on the set size. This proves the assertion after putting the common vertices back.

Discard graphs whose chosen center belongs to the common intersection, and take a common shape for the others. Removing all other factors leaves a nonzero derivative since the operators commute. Empty intersection gives the first or third test. With a shared endpoint, parallel edges give the second. There are two more cases.

* With two shared endpoints $c,d$, pair up centers $x,y$. Use
$$
  2[cx][dx][cy][dy]=[cx]^2[dy]^2+[dx]^2[cy]^2-[cd]^2[xy]^2 .
$$
Each term has a square on a shared endpoint and a fresh vertex or a square on two fresh vertices.
* With just one shared endpoint $c$ and nonparallel edges, pair up the centers $x,y$, writing $s,t$ for their other neighbors. Use
$$
 \begin{aligned}
 2[cx][cy][xs][yt]={}&[cx]^2[ys][yt]+[cy]^2[xs][xt]\\
                    &-[xy]^2[cs][ct]+[cx][cy][xy][st] .
 \end{aligned}
$$
This follows by pairing $[cx]y-[cy]x=-[xy]c$ with $s,t$, then using the bracket relation. Only the last term needs further reduction. Pair up its triangles. With $T(a,b,d)=[ab][bd][da]$ the identity
$$
      2T(c,x,y)T(c,v,w)
          =\det\big([ij]^2\big)_{i\in(c,x,y),\ j\in(c,v,w)}
$$
follows by writing $[ij]^2$ as a bilinear pairing on binary quadratics. Its normalization can be checked on the standard basis columns and their sum. Each nonzero term contains a square from $c$ to a fresh vertex.

In the expansions keep a term still giving a nonzero derivative. Unused factors can be dropped. One of the first two square patterns must then occur arbitrarily many times since there are at most two shared endpoints and the other labels in different groups are disjoint. This contradicts the three vanishings and proves the corollary. $\square$
