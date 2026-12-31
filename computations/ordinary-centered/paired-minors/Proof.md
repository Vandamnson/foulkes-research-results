# Paired minors for an even outer degree

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$.

Let $b=2m$, $1\le a<b$, $g=b-a$, $\lambda\vdash ab$ and $\lambda_1=b+2$. Set
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem (proposed).** The inequality $S\le T$ holds whenever $a\le m$ or $g\ge23$. There is no lower onset in this statement.

By Pieri take $\ell(\lambda)\le a$, padding with zeros. By [whole-partition complementation](../full-determinant/First-rows.md), §1, applied at even width $b+2$, the source multiplicity is that of the complementary label in $h_a[h_2]$. Thus $S=1$ when every row length is even, and $S=0$ otherwise. In the positive case with $a$ even the target is positive by [Weintraub's theorem on even partitions](https://arxiv.org/abs/1003.4474), since the length is at most $b$. We assume $a$ odd and every row length even from now on. The [adjacent case](../cubic-even-tail/Proof.md) was treated separately. In particular the remaining gaps for this even-$b$ first-row question after these arguments are among $3,5,\ldots,21$ with $a>m$. The unrestricted comparison remains open.

Put $n=m+1$. The columns of $\lambda$ occur in equal pairs of heights $a-\delta_j$, with $0\le\delta_j<a$, $\sum_j\delta_j=a$. We can use these heights and inner degree $d=a$, or complement in the $2m$ by $2n$ box (even width) and use
$$
                 h_j=g+\delta_j,\qquad d=g+2 .
$$
In either model we seek a symmetric polynomial on $2m$ sites of common degree $d$, made by averaging the product of two initial minors of height $h_j$ per $j$. An initial minor of height $h$ uses the first $h$ rows of the indicated site vectors. Acting on the corresponding letters by an upper triangular matrix multiplies this minor by the determinant on the first $h$ letters. Thus a nonvanishing average is a highest vector of the required weight. The site degree and the site symmetry give the required plethysm. In what follows a column pair means the two determinants assigned to one $j$.

## 1. A way to force the sites into pairs

Pair the sites $i+,i-$, $1\le i\le m$. Assign colours $1,\ldots,s$ periodically to the $m$ indices. To test a symmetric average, use as the first $s$ coordinates of each input vector a fixed Vandermonde vector for its colour. All initial minors of $h\le s$ such vectors are nonzero on distinct colours. Enlarge the ambient dimension if needed. Further coordinates will be specified below.

A small column pair of height $h\le s$ uses $h$ different indices, one site of each in the first determinant and the opposite sites in the second, ordered by the same indices. The choices are bits. Say a set of indices is separated if every two share a bit position on which they agree and one on which they differ. Then any two sites of different such indices occur together in some column, hence in a survivor have different colours.

Partition the indices into blocks of $s$, with at most one shorter final block. If each block is separated, each full block must use all $s$ colours exactly once on its indices, the two sites of each index equal in colour. Since the multiset of colours is preserved, the partial block then has the same property, using a subset of the colours. All small products in a survivor are squares.

A middle column pair $s<h\le2s$ uses $s$ indices, of which $h-s$ are doubled. A doubled index uses both sites in both columns in the same order. The others use the one-site rule. In a survivor the $s$ indices have distinct colours, by rank in the first $s$ coordinates. Subtract the site vectors of each doubled index from one another inside each determinant. The bottom $h-s$ rows of these differences and the first $s$ rows of the representatives give a block triangular determinant. The determinants agree regardless of the lower coordinates of the undoubled sites. They are generically nonzero for the prescribed colouring. The cost on each site is one for an undoubled index used and two for a doubled one.

When $s=m$ we can also use middle columns for separation. Each colour occurs twice in the entire test. If two omitted sites have the same colour, the projection misses it and the determinant vanishes. Thus code on the omitted sites of a middle column, using undoubled indices. Agreement and disagreement again forbid every cross pair. This forces matching before the square argument. We need no such use when $s<m$.

If every two indices share at least $1+\lceil\log_2 m\rceil$ coded positions, separating bits exist. Choose words successively. A previous word forbids a fraction at most $1/m$, so some choice remains.

## 2. Large outer degree and the dense test

At $a\le m$ reduce to $m\le(3a-1)/2$. When $b\ge3a+1$ we have $\lambda_a\ge b-2(a-1)\ge a+1$. Subtract $a+1$ from all $a$ rows and replace $b$ by $b-a-1\ge2a$. The removed rectangle occurs in outer degree $a+1$, inner degree $a$ by even-width complementation to degree one. Multiplication of highest vectors preserves nonvanishing. Repeat.

Take $s=m$, original heights and degree $a$. Fill supports by consuming $h_j$ consecutive indices at a time from the periodic list $1,\ldots,m,1,\ldots$. Each index occurs $a$ times. Two indices share at least $2a-m-1$ positions by inclusion and exclusion, meeting the bit criterion for odd $a\ge11$ by the bound on $m$ (check $11$ and increase by two). For $a=5,7,9$ the same supports admit separating bits by the short [exhaustive check](small.py). For $a=3$, at $b=6,8$ the two labels $(b+2,b,b-2)$ and $(b+2,b+2,b-4)$ have cubic coefficients $(2,1)$ and $(2,2)$ by the [Newton recursion](../full-determinant/multiplicities.py), also run by [the small check](small.py). At $a=1$ the family is empty.

Now $a>m$, so $g<m$. Use the complemented heights and degree. With $s=m$ use bits on $t_j=\min(h_j,2m-h_j)$ indices in each column pair, coding omissions above height $m$. If $H$ heights exceed $m$, each site's degree is $2H+$ the number of small bits minus the number of middle bits on its index. Fill the small supports cyclically and separately the middle supports cyclically. Their two totals agree modulo $m$ by size, so starting at the same index makes their difference constant. The total number of bits per index varies by at most two. Since $t_j\ge g-\delta_j$, the mean exceeds $g-2$. Each number of bits is odd, so the minimum is at least $g-2$. This proves the claim when
$$
                        2g-m-5\ge1+\lceil\log_2m\rceil. \tag{D}
$$

## 3. A cyclic code for one block

Still take $s=m$. Choose $2\le l\le m/2$ not dividing $m-1$, let $w=\lceil\lfloor m/2\rfloor/l\rceil$ and $u=l+2w$. On $\mathbb Z/m$ use positive positions $0,\ldots,l-1$ and $jl$, negative positions $m-jl+l-1$, $1\le j\le w$. They are disjoint by nondivisibility. Every distance from $1$ to $\lfloor m/2\rfloor$ is a difference of same-sign and of opposite-sign positions, using the initial interval against each progression. Cyclic shifts on $m$ indices and $m$ positions therefore separate all indices with $u$ bits per position and per index. Take the least available $u$ over the permitted choices of $l$.

Put $L=g-u$, $H_*=\lfloor(2m-g)/(m-g+1)\rfloor$, $N=m-\max(0,H_*-1)$. The following tests suffice. All integer ranges include their endpoints.
$$
\begin{gathered}
 H_*\le3,\quad L\ge\max(3,2H_*-1),\quad N-u\ge L+2,\quad 2(m-u)\ge g,\\
 2m-g-H(m-g+1)\le (m-g)\begin{cases}L+1&H=0\\L+2-2H&H>0\end{cases}
 \quad(0\le H\le H_*),\\
 k(L+2)\le\max\{L(N-u),\ LN-k(g-k)\ \text{if }k\ge u\}
                  \quad(L\le k\le g).
\end{gathered}\tag{C}
$$
Reserve a largest column pair, putting the code on the other $m$. There are $H\le H_*$ middle heights. If there are none, fill the reserve with any $h$ indices. Otherwise fill all middle heights first, keeping their prescribed bits undoubled. The second largest height is at most $m+g/2$ by summing the two largest deficits, so this is possible. Each small nonreserved column needs $L+\delta_j$ more indices avoiding its $u$ prescribed ones.

The remaining demand on an index lies in $[L+1,L+2]$ when $H=0$. When $H>0$ it lies in $[L+2-2H,L+1]$, since at most $H-1$ of its $u$ bits were on middle positions. Total demand is correct. For any $k$ indices the available capacity is the sum over remaining small columns of $\min(L+\delta_j,k-p_j)$, where $p_j$ counts prescribed indices from the set in that column. We have $\sum p_j\le ku$. For $k\le L$ capacity is at least $k(N-u)$. For $L\le k\le g$ the bound $L(N-u)$ follows from $\min(L,k-p_j)\ge L(1-p_j/k)$. If $k\ge u$ too, concavity between $p_j=0,u$ gives $\min(L,k-p_j)\ge L-(g-k)p_j/u$, proving the second bound in (C). For $k\ge g$ unused capacity is at most
$$
 \sum(\delta_j-(k-g))_+
 \le \frac{m-k}{m-g}\sum\delta_j
 \le \frac{m-k}{m-g}(2m-g-H(m-g+1)),
$$
since remaining heights are at most $m$. This is covered by the complementary demand by (C). Integral max flow gives the filling, with unit capacity on each allowed incidence. Added bits preserve separation.

## 4. Several blocks and the tall columns

Here $p=(g-1)/2$. Choose $J=3$ or $4$, let $s=Jp$, $q=\lfloor m/s\rfloor\ge2$ and $K=\lceil m/s\rceil$. Take
$$
 A=\max(0,\lceil\log_2 p\rceil+2-J)
 \quad\text{increased by one if }JA\text{ is odd},\qquad
 c=J(J-1)+JA/2,\quad k=2(J-1)+A,\quad C=cK.
$$

### Separating each block

Use the $C$ smallest heights for separation, $c$ per block. Require $C\le m+1$ and set
$$
 e_*=1+\left\lfloor\frac{a}{m+2-C}\right\rfloor\le s-2p,\qquad
 B=\min\left(c,\ k+\left\lceil\frac{3c+e_*-1}{s-2p-e_*+1}\right\rceil\right).
$$
Thus each selected height is $2p+e$ with $1\le e=1+\delta_j\le e_*$. Distribute the selected columns sorted by height round robin over the $K$ blocks. Their sums of $e$ differ by at most $e_*-1$ by telescoping. Their mean per column is at most $1+a/(m+1)<3$, so each block has sum at most $3c+e_*-1$.

Divide the colours into $J$ groups of $p$. Put two columns of bits on every unordered pair of groups, using all their $2p$ colours. In the second keep the bits on one group and flip them on the other. This gives separation across groups. Add one column on every edge of an $A$-regular multigraph without loops on the groups, again using both groups. Such a graph exists by repeated matchings when $J$ is even and by repeated cycles when $A$ is even. Each colour is prescribed $k$ times. On one group, the $J-1$ first columns of the paired choices and the $A$ extra columns give at least $1+\lceil\log_2 p\rceil$ freely chosen bits. Choose distinct words with a common first bit, separating that group.

Fill the $e$ extra places in each small column pair by distinct colours outside its two groups, choosing those least used in previous extra places of that block. The maximum extra load per colour is at most the ceiling in $B$. Indeed just before a colour of previous extra load $v$ is selected, at least $s-2p-e_*+1$ available choices have load at least $v$. Thus every colour occurs between $k$ and $B$ times per block. Use the actual index of that colour in the block. In the partial block, for absent colours borrow each incidence from the full blocks in turn. This preserves separation of the partial block and costs at most $B+\lceil B/q\rceil$ on an index in total.

### Treating larger heights

Classify unassigned columns as small ($h\le s$), middle ($s<h\le 2s$), or tall ($h>2s$). Let
$$
 T_*=\left\lfloor\frac a{2s+1-g}\right\rfloor,\quad
 Q=s\lfloor(m-T_*)/s\rfloor,\quad
 R=\left\lfloor(a+gT_*)/2\right\rfloor,\quad W=2\lceil R/Q\rceil.
$$
If $T_*=0$ use $Q=m,R=W=0$. Require $Q\ge s$ and $4Q+4-g>2m$.

There are at most $T_*$ tall columns. For each odd tall column reserve a private pair index, using the last $v$ indices for $v$ such columns. In that column use opposite members of its private pair, one in each determinant. For every tall column use both members of $r_j=\lfloor h_j/2\rfloor$ nonprivate indices in both determinants in the same order. There are enough nonprivate indices. For $v\ge2$ every tall height is at most $2m-(v-1)(2s+1-g)\le2(m-v)$ by the deficit sum. With one private index the bound $h_j\le2m-1$ suffices.

When there are tall columns take $Q'=s\lfloor(m-v)/s\rfloor\ge Q$. Assign $\min(r_j,Q')$ indices at a time from the periodic list $1,\ldots,Q'$. At most one $r_j$ exceeds $Q'$, since otherwise the two deficits sum to at least $4Q+4-2g>a$. Use the next distinct nonprivate indices after $Q'$ for this excess of fewer than $s$. Every assigned common set contains all colours. The total $\sum r_j\le R$ gives cost per index at most $W$, also covering private pairs. The number of common pairs of any one colour is at most $\sum r_j/s+2$ by cyclic allocation and the possible single excess. Private indices have each colour at most $v/s+1$ times. The total per-colour tall cost is at most $\sum_{\rm tall} h_j/s+5$. For just one tall column, the common indices form an initial segment so $5$ can be replaced by $3$.

In each middle column use one index of each colour. Double $h_j-s$ of these colours chosen from the periodic colour list, continuing from one middle column to the next. The total per-colour middle cost is at most $\sum_{\rm middle} h_j/s+1$. Write $u_i$ for the combined middle and tall cost of colour $i$. For $H$ the number of middle and tall columns and $D_H$ their total deficit, we have
$$
 H\le u_i\le D_H/(s-g)+c_0,\qquad c_0=2\ (J=3),\quad c_0=4\ (J=4).
$$
Indeed for $h>s$ the saving $(h-g)/(s-g)-h/s$ is positive, and for $h>2s$ exceeds $g/(s-g)$, greater than $2$ for $J=3$ and $1$ for $J=4$. Apply the sharper bound with one tall column when necessary.

The following tests ensure enough capacity.
$$
\begin{aligned}
 (d+c-k)K&\le m+1,\qquad dq-BK\ge \lceil a/(s-g)\rceil+c_0,\\
 F&=d-B-\lceil B/q\rceil-W\ge0,\qquad
 \lfloor Q/s\rfloor\lfloor F/2\rfloor\ge\left\lceil a/(2s-g)\right\rceil .
\end{aligned}\tag{B}
$$
Allocate the doubled middle positions only to nonprivate indices. Each such index has capacity at least $F$ after the separating and tall columns. The number of requested doubles of a colour is at most $\lceil a/(2s-g)\rceil$, since $(h-s)/s\le(h-g)/(2s-g)$ for middle columns. Thus the last test suffices. A doubled position is the only usage of its colour in that middle column.

### Filling the remaining small columns

After accounting for the separating, middle and tall incidences, the remaining demand $y_i$ of a colour for the $m+1-C-H$ free small columns satisfies
$$
 \frac{D_{\rm free}}{s-g}
 \le dq-BK-D_H/(s-g)-c_0
 \le y_i\le dK-kK-H\le m+1-C-H .
$$
Here $D_{\rm free}$ is the deficit sum in those columns. Total demand equals the sum of their heights. For a set of $z\le g$ colours its capacity in the free columns is $z(m+1-C-H)$. For $z\ge g$ unused capacity is at most
$$
          \sum_{\rm free}(h_j-z)_+\le (s-z)D_{\rm free}/(s-g)
$$
which is covered by the complementary demand. Integral max flow gives distinct colours in each small column. Within each colour distribute all remaining individual occurrences, including the single middle positions, arbitrarily on its indices up to degree $d$. There is at most one such occurrence per colour in a given column. All sites now have degree $d$.

### Nonvanishing

Give all coordinates beyond the first $s$ independent real standard Gaussian values at every site. For a fixed permutation in the test, a nonzero contribution requires the pair matching by colours from Section 1. Small and middle products are squares. Tall products of even height are also squares. For odd tall columns, condition on all coordinates except the lower coordinates at the private indices in the permuted positions. Those lower coordinates do not affect earlier products since a private index is never doubled in a middle column or used in another tall column. Each odd tall factor has conditional expectation the square of the determinant using the common entries and its last column set to the shared colour vector with lower coordinates zero. Indeed the two omitted random vectors are independent and the determinant is linear there. Thus each permutation term has nonnegative expectation.

For the designated colouring every small determinant is nonzero, and all middle determinants are generically nonzero by the difference computation. Common indices in each tall column include all colours. With the last column fixed in the odd case, choose a basis of $s$ projections including that fixed column, leaving $h-s$ unrestricted lower vectors to fill the other directions. The same rank argument works for even tall columns. All the required squares are simultaneously nonzero almost surely. This proves positivity under the tests.

## 5. Covering the parameters

For $g\ge23$ and $m\ge30p$, use three groups. Here $q\ge10$, $K\le1.1q$, $c=3r$, $k=2r$ where $r=\lceil(\lceil\log_2 p\rceil+3)/2\rceil\le4p/11$ for $p\ge11$, by checking the first powers of two and doubling. Consequently $C\le0.4m$, $e_*\le4$ and $(d+c-k)K\le m$. Also $dq-BK\ge(0.8p+3)q$ whereas $a/(s-g)\le 6.6K$. We have $T_*\le m/(2p)$ and $Q\ge0.85m$, so $4Q+4-g>2m$. Further $R\le(1+23/44)m$ and $W\le4$. Hence $F\ge0.8p-2\ge6$, and $3\lfloor Q/s\rfloor\ge\lceil a/(4p-1)\rceil$ as needed.

For $g\ge257$, $g<m<30p$, use (D) through $m\le5g/3$. Above $5g/3$ use (C). One of $l=\lceil\sqrt m\rceil,\lceil\sqrt m\rceil+1$ does not divide $m-1$, since their product exceeds $m-1$. Thus $u\le2\sqrt m+4\le g/2$, since $m<15g$. Now $H_*\le3$, $L\ge g/2$ and $m-g\ge 2g/3$. The demand ratios in (C) are at most $(2m-g)/(m-g)\le 7/2$, smaller than $L-4$. The last condition follows from $N-u-g\ge g/6-2$ giving $L(N-u)\ge g(L+2)$.

The [finite arithmetic check](criteria.py) covers the 225810 remaining pairs $23\le g<257$, $g$ odd, $g<m<30p$. In order, 14597 satisfy (D), a further 207164 satisfy (C), 3986 use three groups and 63 use four. These tests involve no plethysm evaluations. This proves the proposed theorem. $\square$
