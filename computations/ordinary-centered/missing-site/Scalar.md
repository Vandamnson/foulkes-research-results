# Scalar costs, including the finite first row

Assume
$$
 \begin{gathered}
 K\ge 2^{18},\quad q\ge2,\quad D\ge2,\quad E=K-D,\quad N=E+q,\\
 w=\lceil\sqrt K\rceil,\quad L=\lfloor\log_2 K\rfloor+1,\qquad E\ge4wL,\\
 f=wL,\quad F=\lfloor7E/8\rfloor,\quad
                  r=\lceil 2K/E\rceil+2,\quad C=F+r-2 .
 \end{gathered}                                                       \tag{1}
$$
In particular $L\ge19$, $w\ge512$, $w\ge26L$ by $L\le 2\log_2 w+1$, and
$$
 r\le w/(2L)+3<w/29,\qquad f\le E/4,\qquad
               F\ge3.5wL-1,\qquad f<F\le C\le E .
$$

Take the scalar and transverse modules of [the first-row test](Row.md), with $\nu$ of width $q$. In particular $C_e$ is the direct sum of the full degree $R_t(N+1)$ for $K-t+e<r$ and the power ideal $J_{K-t+e+1}(t,N+1)$ otherwise, one summand at each $0\le t\le K$. Write
$$
 \mathcal R=\bigoplus_{j=0}^{K-1} R_j(N)\simeq P_{K-1}(N),\qquad
 \mathcal L=\bigoplus_{m=0}^K J_{E+2+m}(K-m,N),\quad
 \mathcal J= U_N\otimes P_{K-F}(N),\qquad
 \mathcal B=\mathcal L\oplus\mathcal J^{\oplus(K+1)} .
$$
Here $U_N$ denotes the permutation module, $P_j$ its symmetric powers, and $R_j$ the symmetric powers of the centered module.

**Proposition.** At every height,
$$
 \sum_{e=1}^C\langle C_e,A_e(N+1)\rangle_{N+1}
       +\langle\mathcal B,S_\nu V_N^*\rangle_N
          \le\langle\mathcal R,S_\nu V_N^*\rangle_N .               \tag{2}
$$

## 1. Growth by a positive recurrence

Let
$$
     P_j(z)=\prod_{i=1}^j(1-z^i)^{-1},\qquad
     Q(z)=\prod_{i\ge2}(1-z^i)^{-1},\qquad x=\exp(-1.2/w).
$$
Here a formal variable $z$ distinguishes these partition series from the permutation powers in (2). For either sequence $p(t)=[z^t]P_N(z)$ or $p(t)=[z^t]Q(z)$ we have
$$
                p(s)\le \mathrm e^{6.01} x^{t-s}p(t),
              \qquad 0\le s\le t\le K+1.                            \tag{3}
$$
For $Q$ omit $s=0,t=1$.

Indeed logarithmic differentiation gives
$$
     t p(t)=\sum_{j=1}^t a_j p(t-j),\qquad
      a_j=\sum_{\substack{d\mid j\\ d\ {\rm allowed}}}d ,
$$
where all parts from two through $5w$ are allowed in both series. We have
$$
 \sum_{j=1}^{5w}a_j x^j
  \ \ge\ \sum_{m=1}^{10}\sum_{d=2}^{\lfloor5w/m\rfloor}
                                        d \mathrm e^{-1.2md/w}
  \ \ge\ \frac{\mathrm e^{-1/40}w^2}{1.44}
                \left(\sum_{m=1}^{10}m^{-2}\right)
                   \int_{1/40}^{239/40} u \mathrm e^{-u}\,du
  \ >\ K+1 .
$$
For the middle step integrate $v \mathrm e^{-1.2mv/w}$ over each $[d-1,d]$ and use $1.2m/w<1/40$, then substitute $u=1.2mv/w$. For the last estimate the three factors other than $w^2/1.44$ exceed $.975,1.54,.98$ respectively.

The coefficients of $P_N$ are nondecreasing by adjoining a one. Those of $Q$ are nondecreasing from degree two by increasing a largest part, and are positive from that degree. Thus (3) holds immediately for $t-s\le5w+2$ with the stated exception. For larger gaps apply the recurrence at $t$ and use the inductive lower bound on $p(t-j)$ for $1\le j\le5w$. The sum just estimated gives (3).

## 2. Larger supports by a slide

Let $\theta\vdash N$ and write $\operatorname{maj}(T)$ for the sum of the descents of a standard tableau, with a descent at $i$ when $i+1$ is strictly lower. The multiplicity of $[\theta]$ in $P_j(N)$ is
$$
              [z^j]P_N(z)\sum_{T\text{ of shape }\theta} z^{\operatorname{maj}(T)}.
$$
Indeed use the semistandard count with nonnegative entries bounded by $M$. Weight an entry $v$ by $z^{M-v}$, which gives the same polynomial as weighting by $z^v$ by symmetry. After standardization the complemented word is nonincreasing, with strict drops at descents. Subtracting these drops costs $\operatorname{maj}(T)$, leaving an arbitrary partition of length at most $N$ in the limit $M\to\infty$.

By restriction and branching, for $U_N\otimes P_j(N)$ the corresponding series is
$$
          \frac{P_{N-1}(z)}{1-z}
             \sum_{T'} z^{\operatorname{maj}(T')},
$$
with $T'$ running over standard tableaux of all shapes obtained by removing a corner of $\theta$. Indeed $U_N\otimes P_j(N)$ is induced from the restriction of $P_j(N)$ to $\mathfrak S_{N-1}$, where $U_N$ splits as $U_{N-1}\oplus\mathbf1$. Insert the minimum entry by sliding the empty corner up and left, taking the larger of the available neighbors until the empty box reaches the top left. Add one to all old entries and put one in that box. This bijection to tableaux $T$ of shape $\theta$ is reversed by removing the first entry and sliding the smaller available neighbor back.

The descents of the old entries are preserved during the slide. Each entry can move one step east or south, or stay fixed. A new descent between consecutive entries requires that they used to be in the same row and the second move south. The box just below the first would then still contain a larger value than the second, preventing that move. An old descent could be lost only if the first moves down and the second was one row lower and does not move down. If the latter is strictly left of the former column then the west neighbor of the hole prevents that move. If directly below, the second must just have moved east. The box northeast of it in the old tableau would have contained a larger value and prevented its eastward move. It cannot have been strictly right of the first since a box immediately above it would have an intermediate value. The neighboring boxes used in these comparisons have not yet been moved, by the direction of the path. Consequently
$$
     \operatorname{maj}(T)\le\operatorname{maj}(T')+
                 \#\operatorname{Des}(T')+1
           \le \operatorname{maj}(T')+\sqrt{2K}+1
$$
whenever $\operatorname{maj}(T')\le j\le K$.

For $0\le j\le K-f$ this and (3) bound the multiplicity of $[\theta]$ in $U_N\otimes P_j(N)$ by its multiplicity in $P_{K-1}(N)$ times
$$
              \frac{\mathrm e^{6.01}x^{K-j-\sqrt{2K}-2}}{1-x}
                         \le \mathrm e^8 w x^{K-j}.                         \tag{4}
$$
Indeed for each $T'$ replace $P_{N-1}$ by $P_N$ and compare the coefficient at $j-\operatorname{maj}(T')-i$ to the one at $K-1-\operatorname{maj}(T)$ for each $i\ge0$. Sum the geometric series and use $(1-x)^{-1}\le1+w/1.2\le w$.

For each $f<e\le C$ apply [deletion](../retaining-support/Deletion.md) and restrict $C_e$ to $\mathfrak S_N$. This is allowed since $e+q\le N$. Multiplication by the ideal generators bounds the cost by modules $(\mathbf1\oplus U_N)\otimes P_{K-2m-e-1}(N)$ with $m\ge0$. Likewise $\mathcal L$ costs modules $U_N\otimes P_{K-E-2-2m}(N)$, ignoring negative degrees. The $\mathcal J$ cost occurs $K+1$ times. Since $U_N$ contains $\mathbf1$, by (4) their combined cost relative to $\mathcal R$ at any Specht module is at most
$$
       \mathrm e^8 w\left(\frac{2x^f+x^{4f}}{1-x^2}+(K+1)x^{3.5f-1}\right)<1.
$$
Indeed $(1-x^2)^{-1}\le0.42w$, $x^f=\mathrm e^{-1.2L}$ and $w\le1.003\cdot2^{L/2}$. The expression is bounded by
$$
       1.27\mathrm e^8\, 2^L \mathrm e^{-1.2L}+2.01\mathrm e^8\, 2^{1.5L}\mathrm e^{-4.2L}
$$
which decreases and is below $0.26$ at $L=19$. This also pays the costs on the quotient above $C$, which omit $C_e$.

## 3. Tableau counts through support $f$

Fix $1\le e\le f$. All Specht tails $\kappa$ in $A_e$ have size $c\le e$, and their multiplicities on $N,N+1$ letters agree by [support stability](../simultaneous-powers/Charge.md#2-stability-of-the-transverse-coefficients), since $e+q\le N$ and $2e\le N$. At rank $n$ the Specht shape is $(n-c,\kappa)$.

Use the [semistandard count](../simultaneous-powers/Charge.md#3-the-scalar-inequality) with nonnegative entries of cost equal to their sum. For $R_t$ take the count of weight $t$ minus that of weight $t-1$. For a power ideal $J_\delta(t,n)$ do the same, retaining only tableaux with an entry at least $\delta$ in both degrees. The string hypothesis $2t-1\le n(\delta-1)$ holds for all these ideals by (1), since $Er\ge2K$ for $C_e$ and $E^2>2K$ for $\mathcal L$. In $\mathcal R$ the differences telescope to the ordinary count at weight $K-1$.

Standardize the lower tableau of shape $\kappa$, breaking ties from lower rows to higher rows and from left to right within a row. For each fixed standard tableau the least positive word starts at one and increases by one at each descent, where the next box lies in a lower row. Write $v$ for its sum and $h$ for its maximum, with $v=h=0$ for the empty tableau. Thus
$$
        c\le v\le c(c+1)/2,\qquad h\le c,\qquad h(h+1)/2\le v .
$$
All other words have weakly increasing nonnegative increments, recorded in reverse as a partition $\gamma$ with at most $c$ parts.

First allow arbitrary positive entries in the top row independently of the lower tableau, ignoring the length and the condition on zeros. These entries form a partition. Put $X=K-v$. For $C_e$ the subtraction cancels arbitrary top ones because any threshold is greater than one. Its unrestricted count is
$$
       m+|\lambda|+|\gamma|=X,\quad
       \max(\lambda_1,h+\gamma_1)\ge m+e+1,                         \tag{5}
$$
where $m=K-t$, $\lambda$ has parts at least two, and the inequality is omitted if $m+e<r$. Use a zero first part on the empty partition. The unrestricted count for $\mathcal R$ is the number of such triples of weight $X-1$ without the inequality, interpreting $m$ as the number of top ones.

### Baseline and additional exclusions

First impose the inequality in (5) at every $m$. When $c>0$ the choices with $\lambda_1\le m+c$ and $\gamma_1\le m$ are excluded. By [the first Gaussian identity, equation (7)](../simultaneous-powers/Charge.md#the-unrestricted-top-partition), these exclusions by themselves reduce the unrestricted count without the inequality at $X$ to that at $X-1$. When $c=0$, delete the largest part from each partition of $K$ with parts at least two and set $m$ equal to that part. This gives the required exclusions by separating partitions with a one from those without.

For $h<e$ there are further disjoint exclusions.

* At $c\ge2$ take $\lambda_1\le m+c$ and $\gamma_1=m+1$. By [the second Gaussian identity, equation (8)](../simultaneous-powers/Charge.md#restoring-the-finite-bound-on-the-first-row), their count equals the number of pairs of partitions of total size $X+1$, both with parts at least two, the first with largest part at most $c-1$ and the second nonempty.
* At $c=1$ use the same further exclusions. For $X\ge2$ they correspond to partitions of $X+1$ with parts at least two and repeated largest part, by adjoining two parts $m+1$ to $\lambda$.
* At $c=0$ take $\lambda_1=m+1$. Adjoin one part $m+1$ to obtain the same repeated-largest-part count.

Every exclusion lost when $m+e<r$ is treated as a separate cost in Section 4. The available counts here are unrestricted counts. We charge every possible loss from the finite first row explicitly, so there is no requirement that a partition in an exclusion itself fit a given first row.

## 4. Costs to be paid

Keep the standardization fixed. We encode each of the following costs by a pair $(\alpha,\beta)$ and a few integers, except for the last item which uses its own short list. Write $y=|\alpha|+|\beta|$.

1. The first-row correction for $\mathcal R$ is bounded by the number of top partitions of length greater than $R_0=N-c-\kappa_1$ paired with any allowed lower word. All shorter ones fit with enough zeros. Conjugate this top partition, remove its largest part and call the result $\alpha$. Set $\beta=\gamma$. The removed part is recovered by the total weight. For $C_e$ the error in an upper bound only needs the invalid tableaux at the **subtracted** degree $K-m-1$, since allowing more at the positive degree increases the count. Repeat the construction with that degree and keep $m$. The top row at rank $N+1$ has even more room. In both cases
$$
             y\le K-v-R_0-2\le K-E+2c-v-2 .                        \tag{6}
$$

2. For $\mathcal L$ ignore the subtracted degree and allow unrestricted top partitions. Remove a part witnessing the threshold $E+2+m$ from the top partition or the lower increment $\gamma$, using the largest on the witnessing side and preferring the top if both qualify. This is possible when the lower word witnesses the threshold because $h\le c\le f<E$. Write $\alpha,\beta$ for the remaining top partition and increment. Retain $m$ and the side, which allow recovery. Then
$$
                        y\le D-2-2m-v+h .                           \tag{7}
$$

3. By Frobenius reciprocity $\mathcal J$ is the induction of $\bigoplus_{i=0}^{K-F}P_i(N-1)$ from $\mathfrak S_{N-1}$. Thus the multiplicity counts semistandard tableaux at ordinary weight at most $K-F$ with one additional largest symbol $*$ occurring once, by horizontal Pieri for each entry value. The symbol has cost zero. Store its position as top or lower and the copy number from zero to $K$. In the lower case the symbol is last in the standardized word. Take $\beta$ to be the increments on the remaining initial segment and $\alpha$ the positive ordinary entries of the top row. These data recover the tableau. All ordinary lower entries are positive, and
$$
                      y\le K-F,\qquad y\le K-F-v+h .               \tag{8}
$$

4. When $m+e<r$, allow a cost for every baseline or additional exclusion that the omission could restore. In all these cases the parts of $\lambda$ belong to $[2,r]$ and $\gamma$ has length at most $r$, since $c\le e<r$. Record $m$ and the two lists of length $r$ given by the multiplicities of $1,\ldots,r$ in $\lambda$ and the entries of $\gamma$ padded by zeros. Each integer is at most $K$. Use the empty pair $\alpha,\beta$ here.

When $v>K$ no cost occurs. In particular (8) would require $v-h\le K-F$, impossible since $h\le c\le f<F$. Omissions require $v\le r^2$. We may therefore take $v\le K$ for any nonempty request.

## 5. Growth covers all the costs

For $h<e$ write the number of additional exclusions in Section 3 as
$$
   S_c(X+1)=
   \begin{cases}
      [z^{X+1}]A_c(z)(Q(z)-1), & c\ge2,\quad
                 A_c(z)=\prod_{j=2}^{c-1}(1-z^j)^{-1},\\
      \#\{\text{partitions of }X+1\text{ without ones, largest repeated}\},
                                                 & c=0,1.
   \end{cases}                                                     \tag{9}
$$

For this fixed tableau with $h<e$ pay its own costs, and if $c=e$ or $c=e-1$ pay also two copies of every cost of the column tableau $(1^e)$. In a request use $c',v',h'$ for the parameters of the requested tableau. Thus $c'\le c+1$, $c'\le e$, $v'\ge v$ since the column has least weight $e(e+1)/2$, and $h'\le c'$. For the first three items of Section 4, the remaining pair has $\ell(\beta)\le c+1$. Besides the pair we need the requested copy (own or either of two column copies), one of six possibilities (either of the first-row corrections, either side of deletion, or either placement of the extra symbol), and an integer from $0$ through $K$. Thus there are at most $18(K+1)$ choices besides the pair. For these three items, putting $n=X+1$ locally,
$$
                 n-y\ge \begin{cases}
                        2wL,&c\ge w,\\
                        3wL,&c<w .
                         \end{cases}                               \tag{10}
$$
Indeed the three errors leave at least $E-2c'+3$, $E+3-h'$ and $F+1-h'$ respectively. For $c<w$ use $c'\le w$. In particular a nonempty ordinary request requires $v\le K$.

The omitted levels $m+e<r$ cost at most $3(K+1)^{2r+1}$ choices. Store $m$, the multiplicities of parts $1,\dots,r$ of $\lambda$, and the first $r$ parts of $\gamma$ including zeros, as in Section 4. Each restored exclusion is determined by these records. An omission requires $v\le r^2$.

### Comparing the costs with the additional exclusions

We count all ordinary pairs allowed by (10). For $c\ge2$ and $\delta$ the indicated lower bound in (10), the number of pairs of weight at most $n-\delta$ is
$$
 \begin{aligned}
 [z^{n-\delta}]\frac{P_\infty(z)P_{c+1}(z)}{1-z}
       &=[z^{n-\delta}]A_c(z)Q(z) B_c(z),\\
 B_c(z)&=\frac1{(1-z)^3(1-z^c)(1-z^{c+1})}.
 \end{aligned}
$$
Here $P_\infty(z)=Q(z)/(1-z)$, and we conjugated $\beta$. The factor $(1-z)^{-3}$ includes both ordinary one-parts and the cumulative weight bound. Both exceptional sizes $c,c+1$ are retained, even when $c=2$.

For a contribution at degree $i$ of $A_c$ and degree $j$ of $B_c$ apply (3) to the coefficients of $Q$ at $n-\delta-i-j$ and $n-i$. The latter index is at least $\delta\ge2$, so replacing $Q$ by $Q-1$ there changes nothing. Sum the resulting bound $\mathrm e^{6.01}x^{\delta+j}$ against the other factors. The ordinary requests thus cost at most
$$
             18(K+1)\mathrm e^{6.01} x^\delta B_c(x)\,S_c(n).              \tag{11}
$$
When $c\ge w$ use $B_c(x)\le3w^3$ because $x^c\le \mathrm e^{-1.2}$. At $2\le c<w$ use $B_c(x)\le w^5$. The two resulting ratios in (11) are at most
$$
   54(1.003)^3 \mathrm e^{6.01} 2^{2.5L} \mathrm e^{-2.4L},\qquad
   18(1.003)^5 \mathrm e^{6.01} 2^{3.5L} \mathrm e^{-3.6L}.
$$
Both decrease and are below $0.1$ at $L=19$.

For $c=0,1$ a short padding estimate gives
$$
                [z^{n-9}]Q(z)\le 2(K+1) S_c(n)\qquad(9\le n\le K+1).
                                                                    \tag{12}
$$
To a partition without ones of weight $n-9$ first add two twos. Remove the largest two parts $a\ge b$ and put two copies of $u=\lfloor(a+b)/2\rfloor+1$ in their place. The latter change adds two units if $a+b$ is even, and one if it is odd. In the former case add a three, in the latter two twos. The overall increase is nine. The largest part is repeated since $u>b$ and $u\ge3$. Given $b$ and the parity of $a+b$ one can undo the operation by reading the largest part, removing two copies and the known filler, then restoring $a,b$ and removing two twos. This also works when the filler equals the largest part.

The total pair count is now bounded by the coefficient at $n-\delta$ of $Q(z)(1-z)^{-2}P_2(z)$, since $\ell(\beta)\le2$. Apply (3) to reach $Q$ in degree $n-9$, then (12). As $n=K$ or $K+1$, the ratio to $S_c(n)$ is bounded by
$$
    36(K+1)^2 \mathrm e^{6.01} x^{3wL-9}w^4
       \le 36(1.003)^4\mathrm e^{6.04} 2^{4L}\mathrm e^{-3.6L}<0.1 .
$$

Lastly, whenever omitted exclusions must be paid, $n-9\ge K-r^2-8>0.99w^2$. For $c\ge2$ one may take the empty first partition in (9), and use monotonicity of $Q$ from degree two. For $c=0,1$ use (12). In every case (3) applied from degree zero gives
$$
                S_c(n)\ge\frac{\mathrm e^{-6.01+1.188w}}{2(K+1)} .
$$
The omitted requests have ratio at most
$$
    6(K+1)^{2r+2} \mathrm e^{6.01-1.188w}
          \le 6\exp((w+8L)\log 2+6.01-1.188w)<0.1
$$
by $w\ge26L$ and $w\ge512$. This completes the cost comparison, with room to spare.

## 6. Summing with the transverse multiplicities

The only standard tableau without extra exclusions has $h=e$, so $c=e$ and $\kappa=(1^e)$. Use [the column-tail argument](../growing-row-sum/Scalar.md#3-the-column-tail-at-support-e) at this support. We recall why it applies independently of the scalar parameters. The top tails $c=e$ occur with the multiplicities of the corresponding $\mathfrak S_e$ types in the full-support part of $S_\nu\mathbb C^e$. Relations from centering involve at most $e-1$ freely assigned labels. This uses $e+q\le N$ and $2e\le N$.

Unless the Schur module on $e$ letters is a determinant power or zero, the sign multiplicity there is at most twice the dimension of the other isotypic components in the full-support part. This is equation (4) of the cited argument using diagonal differences and off-diagonal matrix units, valid since $q\ge2$. That other dimension is exactly the multiplicity-weighted number of the other standard tableaux at $c=e$. They can pay twice each. For a determinant power with sign, including the one-letter case, the induced representation survives at support $e$ since all $q\ge2$ columns have height $e$. Pieri supplies a companion with tail $(1^{e-1})$ at the same support. It too has enough extra exclusions. If the determinant power has no sign there is no column cost to cover.

This proves the comparison through support $f$. Together with Section 2 and additivity along the support filtration it proves (2). $\square$
